import React from 'react';
import type { HotspotDef } from '../engine/tenementLayout';
import type { HermanGait } from '../engine/ThreeDioramaEngine';
import type { InputMode } from '../state/gameReducer';

interface ControlDeckProps {
  inputMode: InputMode;
  nearestHotspot: HotspotDef | null;
  concealed: boolean;
  gait: HermanGait;
  crouchOn: boolean;
  creepOn: boolean;
  hurryOn: boolean;
  flashlightOn: boolean;
  onWalkLeft: (down: boolean) => void;
  onWalkRight: (down: boolean) => void;
  onCreepToggle: (down: boolean) => void;
  onHurryToggle: (down: boolean) => void;
  onCrouchToggle: () => void;
  onFlashlightToggle: () => void;
  onInteract: () => void;
}

export const ControlDeck: React.FC<ControlDeckProps> = ({
  inputMode,
  nearestHotspot,
  concealed,
  gait,
  crouchOn,
  creepOn,
  hurryOn,
  flashlightOn,
  onWalkLeft,
  onWalkRight,
  onCreepToggle,
  onHurryToggle,
  onCrouchToggle,
  onFlashlightToggle,
  onInteract,
}) => {
  const actKey = inputMode === 'gamepad' ? 'A' : 'E';
  return (
    <div className="control-deck" data-testid="control-deck">
      <div className="walk-pads">
        <button
          type="button"
          className="touch-pad"
          aria-label="Walk left or up stairs"
          onPointerDown={() => onWalkLeft(true)}
          onPointerUp={() => onWalkLeft(false)}
          onPointerLeave={() => onWalkLeft(false)}
          onPointerCancel={() => onWalkLeft(false)}
        >
          ‹
        </button>
        <button
          type="button"
          className="touch-pad"
          aria-label="Walk right or down stairs"
          onPointerDown={() => onWalkRight(true)}
          onPointerUp={() => onWalkRight(false)}
          onPointerLeave={() => onWalkRight(false)}
          onPointerCancel={() => onWalkRight(false)}
        >
          ›
        </button>
        <button
          type="button"
          className={`touch-pad ${hurryOn || gait === 'hurry' ? 'active' : ''}`}
          aria-pressed={hurryOn}
          onPointerDown={() => onHurryToggle(true)}
          onPointerUp={() => onHurryToggle(false)}
          onPointerLeave={() => onHurryToggle(false)}
          onPointerCancel={() => onHurryToggle(false)}
        >
          HURRY
        </button>
        <button
          type="button"
          className={`touch-pad ${creepOn || gait === 'creep' ? 'active' : ''}`}
          aria-pressed={creepOn}
          onPointerDown={() => onCreepToggle(true)}
          onPointerUp={() => onCreepToggle(false)}
          onPointerLeave={() => onCreepToggle(false)}
          onPointerCancel={() => onCreepToggle(false)}
        >
          CREEP
        </button>
        <button
          type="button"
          className={`touch-pad ${crouchOn ? 'active' : ''}`}
          aria-pressed={crouchOn}
          onClick={onCrouchToggle}
        >
          CROUCH
        </button>
        <button
          type="button"
          className={`touch-pad ${flashlightOn ? 'active' : ''}`}
          aria-pressed={flashlightOn}
          onClick={onFlashlightToggle}
        >
          LAMP
        </button>
        <span className="input-hint-strip">
          {inputMode === 'gamepad'
            ? 'L-STICK WALK · RT HURRY · LB CREEP · RB LAMP'
            : 'A/D WALK · DBL-TAP HURRY · SHIFT CREEP · C CROUCH · F LAMP'}
        </span>
      </div>

      {concealed ? (
        <div className="context-cta concealed">IN PILLAR SHADOW · CONCEALED</div>
      ) : nearestHotspot ? (
        <button
          type="button"
          className="context-cta"
          onClick={onInteract}
          data-testid="context-cta"
        >
          <span className="key-cap">{actKey}</span>
          {nearestHotspot.verb}
        </button>
      ) : null}
    </div>
  );
};
