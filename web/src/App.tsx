import React, { useCallback, useEffect, useMemo, useReducer, useRef, useState } from 'react';
import { NoirAudioEngine } from './audio/NoirAudioEngine';
import {
  ThreeDioramaEngine,
  type EngineHudSnapshot,
  type HermanContextPose,
} from './engine/ThreeDioramaEngine';
import { sampleNavSpline } from './engine/tenementLayout';
import {
  applyAuditQueryOverrides,
  computeActiveLead,
  createInitialState,
  gameReducer,
  isLedgerReadyToLink,
  loadSavedState,
  persistGameState,
} from './state/gameReducer';
import { getDialogueTurn, type DialogueChoice } from './state/chapterScript';
import { PrologueCurtain } from './components/PrologueCurtain';
import { HudBar } from './components/HudBar';
import { ControlDeck } from './components/ControlDeck';
import { DialogueStage } from './components/DialogueStage';
import { TactileModal } from './components/TactileModal';
import { PocketLedger } from './components/PocketLedger';
import { CaseDossier } from './components/CaseDossier';
import { SettingsModal } from './components/SettingsModal';

function initAppState() {
  const saved = loadSavedState();
  const base = saved ? saved : createInitialState();
  return applyAuditQueryOverrides(base);
}

function deriveContextPose(state: ReturnType<typeof initAppState>): HermanContextPose {
  if (state.activeModal === 'ledger') return 'ledger';
  if (state.activeModal === 'phone' || state.activeDialogue === 'phone' || state.activeDialogue === 'nadia') {
    return 'phone';
  }
  if (state.activeModal === 'desk') return 'revolver';
  return 'none';
}

export const App: React.FC = () => {
  const [state, dispatch] = useReducer(gameReducer, undefined, initAppState);
  const stateRef = useRef(state);
  stateRef.current = state;

  const webglHostRef = useRef<HTMLDivElement | null>(null);
  const audioRef = useRef<NoirAudioEngine | null>(null);
  const engineRef = useRef<ThreeDioramaEngine | null>(null);

  const [hudSnap, setHudSnap] = useState<EngineHudSnapshot>(() => ({
    sample: sampleNavSpline(state.pathDist),
    nearestHotspot: null,
    hotspotsProjected: [],
    soundRings: [],
    exposedInHeadlights: false,
    sedanAlertActive: false,
    gait: 'idle',
    flashlightOn: false,
    drawCalls: 0,
  }));

  const [crouchOn, setCrouchOn] = useState(false);
  const [flashlightOn, setFlashlightOn] = useState(false);
  const [creepUi, setCreepUi] = useState(false);
  const [hurryUi, setHurryUi] = useState(false);

  const crouchRef = useRef(false);
  const flashlightRef = useRef(false);
  crouchRef.current = crouchOn;
  flashlightRef.current = flashlightOn;

  const keysHeldRef = useRef({ left: false, right: false, creep: false, hurry: false, dblTapHurry: false });
  const touchHeldRef = useRef({ left: false, right: false, creep: false, hurry: false });
  const lastTapRef = useRef<{ key: 'left' | 'right' | null; ts: number }>({ key: null, ts: 0 });
  const phoneCallQueuedRef = useRef(false);

  const qp = useMemo(
    () => (typeof window !== 'undefined' ? new URLSearchParams(window.location.search) : new URLSearchParams()),
    []
  );

  // Lazy-create audio engine once
  if (!audioRef.current) {
    audioRef.current = new NoirAudioEngine();
  }
  const audio = audioRef.current;

  useEffect(() => {
    audio.setEnabled(state.settings.audioEnabled);
  }, [audio, state.settings.audioEnabled]);

  // Persist save state on milestone updates and lifecycle hide
  useEffect(() => {
    persistGameState(state);
  }, [
    state.prologueDone,
    state.mirrorWiped,
    state.deskStubFound,
    state.door4AUnlocked,
    state.phoneLifted,
    state.box4ATorn,
    state.deductionConfirmed,
    state.spliceCount,
    state.nadiaCompleted,
    state.settings,
  ]);

  // Sync CSS type-scale token cleanly
  useEffect(() => {
    document.documentElement.style.setProperty('--type-scale', String(state.settings.textScale));
  }, [state.settings.textScale]);

  // Whisper auto-dismiss after 4.2s
  useEffect(() => {
    if (!state.whisper) return;
    const tid = window.setTimeout(() => dispatch({ type: 'SET_WHISPER', text: null }), 4200);
    return () => window.clearTimeout(tid);
  }, [state.whisperId, state.whisper]);

  // Boot Three.js 2.5D Cutaway Engine once on mount
  useEffect(() => {
    const host = webglHostRef.current;
    if (!host) return;
    const st = stateRef.current;
    const eng = new ThreeDioramaEngine(
      host,
      audio,
      st.pathDist,
      {
        moveAxis: 0,
        creepHeld: false,
        hurryHeld: false,
        crouchHeld: false,
        flashlightOn: false,
        contextPose: deriveContextPose(st),
        locked: Boolean(st.activeModal || st.activeDialogue || !st.prologueDone || st.chapterFinished),
        door4AUnlocked: st.door4AUnlocked,
        nadiaCompleted: st.nadiaCompleted,
        berth14Route: st.berth14Route,
        forceSweepAudit: qp.get('sweep') === '1',
        forceSpliceAudit: qp.get('splice') === '1',
        settings: st.settings,
      },
      {
        onHudSync: (snap) => {
          setHudSnap(snap);
          (window as unknown as Record<string, unknown>).__BALLAST_AUDIT__ = {
            zone: snap.sample.zone,
            pathDist: Number(snap.sample.pathDist.toFixed(2)),
            x: Number(snap.sample.x.toFixed(2)),
            y: Number(snap.sample.y.toFixed(2)),
            z: Number(snap.sample.z.toFixed(2)),
            onStairs: snap.sample.onStairs,
            behindRailing: snap.sample.behindRailing,
            inPillarShadow: snap.sample.inPillarShadow,
            gait: snap.gait,
            flashlightOn: snap.flashlightOn,
            drawCalls: snap.drawCalls,
          };
        },
        onSplineMoved: (dist) => dispatch({ type: 'SET_PATH_DIST', pathDist: dist }),
        onCaughtByHeadlights: () => dispatch({ type: 'INCREMENT_SPLICE' }),
        onReachedCurbExit: () => dispatch({ type: 'FINISH_CHAPTER' }),
        onAutoTriggerNadia: () => dispatch({ type: 'OPEN_DIALOGUE', scene: 'nadia', turn: 0 }),
      }
    );
    engineRef.current = eng;

    // Emit initial landing ambient ring when deep-linking directly to 4F phone audit
    if (qp.get('ring') === '1') {
      eng.emitSoundRing(12.5, 13.5, -1.5, 'ring · ring', false);
    }

    return () => {
      eng.dispose();
      engineRef.current = null;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const syncMovementVector = useCallback(() => {
    const k = keysHeldRef.current;
    const t = touchHeldRef.current;
    const left = k.left || t.left;
    const right = k.right || t.right;
    const axis = (right ? 1 : 0) - (left ? 1 : 0);
    const creep = k.creep || t.creep;
    const hurry = k.hurry || k.dblTapHurry || t.hurry;
    const st = stateRef.current;
    setCreepUi(creep);
    setHurryUi(hurry);
    engineRef.current?.syncInputState({
      moveAxis: axis,
      creepHeld: creep,
      hurryHeld: hurry,
      crouchHeld: crouchRef.current,
      flashlightOn: flashlightRef.current,
      contextPose: deriveContextPose(st),
      locked: Boolean(st.activeModal || st.activeDialogue || !st.prologueDone || st.chapterFinished),
      door4AUnlocked: st.door4AUnlocked,
      nadiaCompleted: st.nadiaCompleted,
      berth14Route: st.berth14Route,
      forceSweepAudit: qp.get('sweep') === '1',
      forceSpliceAudit: qp.get('splice') === '1',
      settings: st.settings,
    });
  }, [qp]);

  const toggleCrouch = useCallback(() => {
    audio.unlock();
    crouchRef.current = !crouchRef.current;
    setCrouchOn(crouchRef.current);
    syncMovementVector();
  }, [audio, syncMovementVector]);

  const toggleFlashlight = useCallback(() => {
    audio.unlock();
    audio.playFlashlightClick();
    flashlightRef.current = !flashlightRef.current;
    setFlashlightOn(flashlightRef.current);
    syncMovementVector();
  }, [audio, syncMovementVector]);

  // Keep engine synced whenever React overlay/door/settings flags change
  useEffect(() => {
    syncMovementVector();
  }, [
    state.activeModal,
    state.activeDialogue,
    state.prologueDone,
    state.chapterFinished,
    state.door4AUnlocked,
    state.nadiaCompleted,
    state.berth14Route,
    state.settings,
    crouchOn,
    flashlightOn,
    syncMovementVector,
  ]);

  const triggerHotspot = useCallback(
    (id: string) => {
      audio.unlock();
      engineRef.current?.triggerInteractPose(0.65);
      if (id === 'mirror') {
        dispatch({ type: 'OPEN_MODAL', modal: 'mirror' });
      } else if (id === 'bed') {
        audio.playSpringCreak();
        engineRef.current?.emitSoundRing(3.3, 12.6, -0.75, 'creak', false);
        dispatch({ type: 'INSPECT_IRON_BED' });
      } else if (id === 'desk') {
        dispatch({ type: 'OPEN_MODAL', modal: 'desk' });
      } else if (id === 'door4a') {
        audio.playDoorKnock();
        engineRef.current?.triggerRecoil(0.07);
        engineRef.current?.emitSoundRing(8.85, 13.4, -0.2, 'knock · knock', false);
        dispatch({ type: 'OPEN_DIALOGUE', scene: 'kowal', turn: 0 });
      } else if (id === 'phone') {
        dispatch({ type: 'OPEN_MODAL', modal: 'phone' });
      } else if (id === 'pillar') {
        dispatch({ type: 'SET_PATH_DIST', pathDist: 37.9 });
        engineRef.current?.teleportDist(37.9);
      } else if (id === 'box4a') {
        dispatch({ type: 'OPEN_MODAL', modal: 'envelope' });
      } else if (id === 'street_door') {
        engineRef.current?.teleportDist(44.6);
        dispatch({ type: 'SET_PATH_DIST', pathDist: 44.6 });
      } else if (id === 'dog') {
        audio.playFeltNote(220);
        dispatch({ type: 'VISIT_DOG' });
      } else if (id === 'nadia') {
        audio.playPhoneRing();
        engineRef.current?.emitSoundRing(37.1, 1.25, 0.15, 'ch. 6', true);
        dispatch({ type: 'OPEN_DIALOGUE', scene: 'nadia', turn: 0 });
      }
    },
    [audio]
  );

  const activeTurnData = useMemo(() => {
    if (!state.activeDialogue) return null;
    return getDialogueTurn(state.activeDialogue, state.dialogueTurn, state);
  }, [state]);

  const handleDialogueChoice = useCallback(
    (choice: DialogueChoice) => {
      const st = stateRef.current;
      if (!st.activeDialogue || !activeTurnData) return;

      dispatch({
        type: 'APPEND_LOG',
        entry: {
          id: `${st.activeDialogue}_t${st.dialogueTurn}`,
          speaker: activeTurnData.speaker,
          line: activeTurnData.line,
          choiceLabel: choice.label,
          isSilence: choice.isSilence,
        },
      });

      const fx = choice.onSelect?.(st);
      if (fx?.kowalOutcome) {
        dispatch({ type: 'SET_KOWAL_OUTCOME', stance: fx.kowalOutcome });
      }
      if (fx?.confrontPhone) {
        dispatch({ type: 'MARK_PHONE_LIFTED', confronted: true });
      }
      if (fx?.unlockDoor4A) {
        audio.playCylinderClick();
        dispatch({ type: 'SET_KOWAL_OUTCOME', stance: st.kowalStance ?? 'pressed', unlockDoor: true });
        dispatch({ type: 'CLOSE_OVERLAYS' });
        return;
      }
      if (fx?.finishNadia) {
        dispatch({ type: 'COMPLETE_NADIA', route: fx.finishNadia });
        return;
      }
      if (choice.nextTurn !== undefined) {
        dispatch({ type: 'SET_DIALOGUE_TURN', turn: choice.nextTurn });
      } else {
        dispatch({ type: 'CLOSE_OVERLAYS' });
      }
    },
    [activeTurnData, audio]
  );

  // Keyboard bindings (WASD / Arrows / Dbl-Tap & Alt Hurry / Shift Creep / C Crouch / F Lamp / E / N / Tab / 1-3 / Esc)
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      dispatch({ type: 'SET_INPUT_MODE', mode: 'kbm' });
      audio.unlock();
      const st = stateRef.current;

      if (!st.prologueDone) {
        if (e.code === 'Space' || e.code === 'Enter') {
          e.preventDefault();
          dispatch({ type: 'ADVANCE_PROLOGUE' });
        }
        return;
      }
      if (e.code === 'Escape') {
        if (st.activeModal) dispatch({ type: 'CLOSE_OVERLAYS' });
        else if (!st.activeDialogue && !st.chapterFinished) dispatch({ type: 'OPEN_MODAL', modal: 'settings' });
        return;
      }
      if (e.code === 'KeyN' || e.code === 'Tab') {
        e.preventDefault();
        if (st.activeModal === 'ledger') dispatch({ type: 'CLOSE_OVERLAYS' });
        else if (!st.activeDialogue && !st.chapterFinished) dispatch({ type: 'OPEN_MODAL', modal: 'ledger' });
        return;
      }
      if (st.activeDialogue && activeTurnData) {
        if (e.key === '1' || e.key === '2' || e.key === '3') {
          const ch = activeTurnData.choices[Number(e.key) - 1];
          if (ch) handleDialogueChoice(ch);
        }
        return;
      }
      if (e.code === 'KeyA' || e.code === 'ArrowLeft' || e.code === 'KeyW' || e.code === 'ArrowUp') {
        if (!e.repeat && !keysHeldRef.current.left) {
          const now = performance.now();
          if (lastTapRef.current.key === 'left' && now - lastTapRef.current.ts <= 260) {
            keysHeldRef.current.dblTapHurry = true;
            if (crouchRef.current) {
              crouchRef.current = false;
              setCrouchOn(false);
            }
          }
          lastTapRef.current = { key: 'left', ts: now };
        }
        keysHeldRef.current.left = true;
        syncMovementVector();
      } else if (e.code === 'KeyD' || e.code === 'ArrowRight' || e.code === 'KeyS' || e.code === 'ArrowDown') {
        if (!e.repeat && !keysHeldRef.current.right) {
          const now = performance.now();
          if (lastTapRef.current.key === 'right' && now - lastTapRef.current.ts <= 260) {
            keysHeldRef.current.dblTapHurry = true;
            if (crouchRef.current) {
              crouchRef.current = false;
              setCrouchOn(false);
            }
          }
          lastTapRef.current = { key: 'right', ts: now };
        }
        keysHeldRef.current.right = true;
        syncMovementVector();
      } else if (e.code === 'ShiftLeft' || e.code === 'ShiftRight') {
        keysHeldRef.current.creep = true;
        syncMovementVector();
      } else if (e.code === 'AltLeft' || e.code === 'AltRight') {
        keysHeldRef.current.hurry = true;
        if (crouchRef.current) {
          crouchRef.current = false;
          setCrouchOn(false);
        }
        syncMovementVector();
      } else if (e.code === 'KeyC' && !e.repeat && !st.activeModal) {
        toggleCrouch();
      } else if (e.code === 'KeyF' && !e.repeat && !st.activeModal) {
        toggleFlashlight();
      } else if ((e.code === 'KeyE' || e.code === 'Space') && !st.activeModal) {
        e.preventDefault();
        if (hudSnap.nearestHotspot) triggerHotspot(hudSnap.nearestHotspot.id);
      }
    };

    const onKeyUp = (e: KeyboardEvent) => {
      if (e.code === 'KeyA' || e.code === 'ArrowLeft' || e.code === 'KeyW' || e.code === 'ArrowUp') {
        keysHeldRef.current.left = false;
        if (!keysHeldRef.current.right) keysHeldRef.current.dblTapHurry = false;
        syncMovementVector();
      } else if (e.code === 'KeyD' || e.code === 'ArrowRight' || e.code === 'KeyS' || e.code === 'ArrowDown') {
        keysHeldRef.current.right = false;
        if (!keysHeldRef.current.left) keysHeldRef.current.dblTapHurry = false;
        syncMovementVector();
      } else if (e.code === 'ShiftLeft' || e.code === 'ShiftRight') {
        keysHeldRef.current.creep = false;
        syncMovementVector();
      } else if (e.code === 'AltLeft' || e.code === 'AltRight') {
        keysHeldRef.current.hurry = false;
        syncMovementVector();
      }
    };

    window.addEventListener('keydown', onKeyDown);
    window.addEventListener('keyup', onKeyUp);
    return () => {
      window.removeEventListener('keydown', onKeyDown);
      window.removeEventListener('keyup', onKeyUp);
    };
  }, [
    activeTurnData,
    audio,
    handleDialogueChoice,
    hudSnap.nearestHotspot,
    syncMovementVector,
    toggleCrouch,
    toggleFlashlight,
    triggerHotspot,
  ]);

  // Lightweight Steam Deck / Controller Gamepad polling loop
  useEffect(() => {
    let raf = 0;
    let prevA = false;
    let prevB = false;
    let prevY = false;
    let prevRB = false;

    const poll = () => {
      raf = requestAnimationFrame(poll);
      const pads = navigator.getGamepads?.();
      const pad = pads?.[0];
      if (!pad) return;

      const ax = Math.abs(pad.axes[0] || 0) > 0.18 ? pad.axes[0] : 0;
      const dLeft = pad.buttons[14]?.pressed ? -1 : 0;
      const dRight = pad.buttons[15]?.pressed ? 1 : 0;
      const move = ax !== 0 ? ax : dLeft + dRight;
      const lb = Boolean(pad.buttons[4]?.pressed);
      const rb = Boolean(pad.buttons[5]?.pressed);
      const rt = Boolean(pad.buttons[7]?.pressed || (pad.buttons[7]?.value ?? 0) > 0.35);
      const btnA = Boolean(pad.buttons[0]?.pressed);
      const btnB = Boolean(pad.buttons[1]?.pressed);
      const btnY = Boolean(pad.buttons[3]?.pressed);

      if (Math.abs(move) > 0.15 || btnA || btnB || btnY || lb || rb || rt) {
        dispatch({ type: 'SET_INPUT_MODE', mode: 'gamepad' });
      }

      const st = stateRef.current;
      if (btnA && !prevA) {
        if (!st.prologueDone) dispatch({ type: 'ADVANCE_PROLOGUE' });
        else if (st.activeDialogue && activeTurnData) handleDialogueChoice(activeTurnData.choices[0]);
        else if (!st.activeModal && hudSnap.nearestHotspot) triggerHotspot(hudSnap.nearestHotspot.id);
      }
      if (btnB && !prevB && st.activeModal) {
        dispatch({ type: 'CLOSE_OVERLAYS' });
      }
      if (btnY && !prevY && st.prologueDone && !st.activeDialogue) {
        dispatch({ type: st.activeModal === 'ledger' ? 'CLOSE_OVERLAYS' : 'OPEN_MODAL', modal: 'ledger' });
      }
      if (rb && !prevRB && st.prologueDone && !st.activeModal && !st.activeDialogue) {
        toggleFlashlight();
      }
      if (rt && crouchRef.current) {
        crouchRef.current = false;
        setCrouchOn(false);
      }

      prevA = btnA;
      prevB = btnB;
      prevY = btnY;
      prevRB = rb;

      if (st.inputMode === 'gamepad') {
        engineRef.current?.syncInputState({
          moveAxis: move,
          creepHeld: lb,
          hurryHeld: rt,
          crouchHeld: crouchRef.current,
          flashlightOn: flashlightRef.current,
          contextPose: deriveContextPose(st),
          locked: Boolean(st.activeModal || st.activeDialogue || !st.prologueDone || st.chapterFinished),
          door4AUnlocked: st.door4AUnlocked,
          nadiaCompleted: st.nadiaCompleted,
          berth14Route: st.berth14Route,
          forceSweepAudit: qp.get('sweep') === '1',
          forceSpliceAudit: qp.get('splice') === '1',
          settings: st.settings,
        });
      }
    };
    raf = requestAnimationFrame(poll);
    return () => cancelAnimationFrame(raf);
  }, [activeTurnData, handleDialogueChoice, hudSnap.nearestHotspot, qp, toggleFlashlight, triggerHotspot]);

  const activeLead = computeActiveLead(state);
  const ledgerReady = isLedgerReadyToLink(state);
  const matteOpen = Boolean(state.activeDialogue || (state.nadiaCompleted && state.pathDist > 51));

  return (
    <main
      className={`app-shell ${state.settings.highContrast ? 'high-contrast' : ''} ${
        state.settings.reducedMotion ? 'reduced-motion' : ''
      }`}
    >
      {/* Cinema 35mm Letterbox Bars */}
      <div className={`cinema-matte top ${matteOpen ? 'open' : ''}`} />
      <div className={`cinema-matte bottom ${matteOpen ? 'open' : ''}`} />

      {/* 60fps WebGL2 2.5D Cutaway Diorama Canvas Host */}
      <div
        ref={webglHostRef}
        className="webgl-host"
        onClick={(e) => {
          if (!state.prologueDone || state.activeModal || state.activeDialogue) return;
          engineRef.current?.setWalkTargetAtClientPoint(e.clientX, e.clientY, false);
        }}
        onDoubleClick={(e) => {
          if (!state.prologueDone || state.activeModal || state.activeDialogue) return;
          if (crouchRef.current) {
            crouchRef.current = false;
            setCrouchOn(false);
          }
          engineRef.current?.setWalkTargetAtClientPoint(e.clientX, e.clientY, true);
        }}
      />

      {/* World-Projected Hotspots & Diegetic Comic Sound Rings */}
      {state.prologueDone && !state.chapterFinished && (
        <div className="world-overlay">
          {hudSnap.hotspotsProjected.map((h) => (
            <button
              key={h.id}
              type="button"
              data-hotspot={h.id}
              className={`hotspot-pill ${h.near ? 'near' : ''} ${h.oxblood ? 'oxblood' : ''}`}
              style={{ left: h.sx, top: Math.max(54, h.sy) }}
              onClick={(e) => {
                e.stopPropagation();
                triggerHotspot(h.id);
              }}
            >
              {h.label}
            </button>
          ))}

          {hudSnap.soundRings.map((r) => {
            const sz = 24 + r.progress * 74;
            return (
              <div
                key={r.id}
                className={`sound-ring ${r.oxblood ? 'oxblood' : ''}`}
                style={{ left: r.screenX, top: r.screenY, opacity: Math.max(0, 1 - r.progress) }}
              >
                <div className="sound-ring-circle" style={{ width: sz, height: sz }} />
                <span className="sound-ring-lbl">{r.label}</span>
              </div>
            );
          })}
        </div>
      )}

      {/* Top Editorial HUD */}
      {state.prologueDone && !state.chapterFinished && (
        <HudBar
          zoneLabel={hudSnap.sample.zoneLabel}
          leadText={activeLead}
          ledgerReady={ledgerReady}
          clueCount={state.clues.length}
          audioEnabled={state.settings.audioEnabled}
          inputMode={state.inputMode}
          onOpenLedger={() => dispatch({ type: 'OPEN_MODAL', modal: 'ledger' })}
          onToggleAudio={() =>
            dispatch({ type: 'UPDATE_SETTINGS', patch: { audioEnabled: !state.settings.audioEnabled } })
          }
          onOpenSettings={() => dispatch({ type: 'OPEN_MODAL', modal: 'settings' })}
        />
      )}

      {/* Quiet Non-Blocking Environmental Whisper */}
      {state.whisper && state.prologueDone && !state.activeDialogue && !state.activeModal && (
        <div className="whisper-toast">{state.whisper}</div>
      )}

      {/* Bottom Walk Pads + Context CTA */}
      {state.prologueDone && !state.activeDialogue && !state.activeModal && !state.chapterFinished && (
        <ControlDeck
          inputMode={state.inputMode}
          nearestHotspot={hudSnap.nearestHotspot}
          concealed={hudSnap.sample.inPillarShadow}
          gait={hudSnap.gait}
          crouchOn={crouchOn}
          creepOn={creepUi}
          hurryOn={hurryUi}
          flashlightOn={flashlightOn}
          onWalkLeft={(down) => {
            dispatch({ type: 'SET_INPUT_MODE', mode: 'touch' });
            audio.unlock();
            touchHeldRef.current.left = down;
            syncMovementVector();
          }}
          onWalkRight={(down) => {
            dispatch({ type: 'SET_INPUT_MODE', mode: 'touch' });
            audio.unlock();
            touchHeldRef.current.right = down;
            syncMovementVector();
          }}
          onCreepToggle={(down) => {
            touchHeldRef.current.creep = down;
            syncMovementVector();
          }}
          onHurryToggle={(down) => {
            touchHeldRef.current.hurry = down;
            if (down && crouchRef.current) {
              crouchRef.current = false;
              setCrouchOn(false);
            }
            syncMovementVector();
          }}
          onCrouchToggle={toggleCrouch}
          onFlashlightToggle={toggleFlashlight}
          onInteract={() => {
            if (hudSnap.nearestHotspot) triggerHotspot(hudSnap.nearestHotspot.id);
          }}
        />
      )}

      {/* Portrait-Framed Graphic-Novel Dialogue Stage */}
      {activeTurnData && state.prologueDone && !state.chapterFinished && (
        <DialogueStage
          turnData={activeTurnData}
          instantReveal={state.settings.instantReveal}
          reducedMotion={state.settings.reducedMotion}
          onChoose={handleDialogueChoice}
        />
      )}

      {/* Tactile Inspection Modals */}
      {(state.activeModal === 'mirror' ||
        state.activeModal === 'desk' ||
        state.activeModal === 'phone' ||
        state.activeModal === 'envelope') && (
        <TactileModal
          kind={state.activeModal}
          state={state}
          audio={audio}
          onClose={() => {
            const wasPhoneTrigger = phoneCallQueuedRef.current;
            phoneCallQueuedRef.current = false;
            dispatch({ type: 'CLOSE_OVERLAYS' });
            if (wasPhoneTrigger) {
              dispatch({ type: 'OPEN_DIALOGUE', scene: 'phone', turn: 0 });
            }
          }}
          onMirrorWiped={() => dispatch({ type: 'MARK_MIRROR_WIPED' })}
          onDeskStubFound={() => dispatch({ type: 'MARK_DESK_STUB' })}
          onDrawerAction={(field) => dispatch({ type: 'MARK_DRAWER_STATE', field })}
          onPhoneLifted={() => {
            phoneCallQueuedRef.current = true;
            dispatch({ type: 'MARK_PHONE_LIFTED' });
          }}
          onEnvelopeTorn={() => dispatch({ type: 'MARK_BOX4A_TORN' })}
        />
      )}

      {/* Pocket Ledger Notebook + 'Script Scribbles' */}
      {state.activeModal === 'ledger' && (
        <PocketLedger
          state={state}
          audio={audio}
          onConfirmDeduction={() => dispatch({ type: 'CONFIRM_DEDUCTION' })}
          onDismissMessage={(msg) => dispatch({ type: 'SET_WHISPER', text: msg })}
          onReplayChapter={() => {
            engineRef.current?.teleportDist(3.6);
            dispatch({ type: 'RESET_CHAPTER' });
          }}
          onClose={() => dispatch({ type: 'CLOSE_OVERLAYS' })}
        />
      )}

      {/* Accessibility & Engine Settings */}
      {state.activeModal === 'settings' && (
        <SettingsModal
          settings={state.settings}
          drawCalls={hudSnap.drawCalls}
          onUpdate={(patch) => dispatch({ type: 'UPDATE_SETTINGS', patch })}
          onClose={() => dispatch({ type: 'CLOSE_OVERLAYS' })}
        />
      )}

      {/* 35mm Cold-Open Prologue Curtain */}
      {!state.prologueDone && (
        <PrologueCurtain
          beat={state.prologueBeat}
          hasSavedSession={state.hasSavedSession}
          onAdvance={() => {
            audio.unlock();
            audio.playFeltNote(293.66);
            dispatch({ type: 'ADVANCE_PROLOGUE' });
          }}
          onSkip={(resume) => {
            audio.unlock();
            if (resume) {
              const saved = loadSavedState();
              if (saved) engineRef.current?.teleportDist(saved.pathDist);
            }
            dispatch({ type: 'SKIP_PROLOGUE', resume });
          }}
        />
      )}

      {/* Chapter 01 Archival Case Dossier */}
      {state.chapterFinished && (
        <CaseDossier
          state={state}
          onReplay={() => {
            engineRef.current?.teleportDist(3.6);
            dispatch({ type: 'RESET_CHAPTER' });
          }}
        />
      )}
    </main>
  );
};
export default App;
