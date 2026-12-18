import React, { useState } from 'react';
import type { GameState } from '../state/gameReducer';
import type { NoirAudioEngine } from '../audio/NoirAudioEngine';

interface PocketLedgerProps {
  state: GameState;
  audio: NoirAudioEngine;
  onConfirmDeduction: () => void;
  onDismissMessage: (msg: string) => void;
  onReplayChapter: () => void;
  onClose: () => void;
}

export const PocketLedger: React.FC<PocketLedgerProps> = ({
  state,
  audio,
  onConfirmDeduction,
  onDismissMessage,
  onReplayChapter,
  onClose,
}) => {
  const [tab, setTab] = useState<'notes' | 'log' | 'dossier'>('notes');
  const [selectedId, setSelectedId] = useState<string | null>(null);

  const handleClueTap = (id: string) => {
    if (state.deductionConfirmed) return;
    if (!selectedId) {
      setSelectedId(id);
      return;
    }
    if (selectedId === id) {
      setSelectedId(null);
      return;
    }
    const pair = new Set([selectedId, id]);
    setSelectedId(null);
    if (pair.has('desk_stub_2210') && pair.has('box4a_crane04_slip')) {
      audio.playPenScratch();
      onConfirmDeduction();
    } else {
      onDismissMessage('No — those two entries do not contradict each other.');
    }
  };

  return (
    <div className="modal-overlay" data-testid="modal-ledger" onClick={onClose}>
      <div className="modal-card" style={{ width: 'min(900px, 96vw)' }} onClick={(e) => e.stopPropagation()}>
        <header className="modal-header">
          <div className="modal-title">HERMAN’S POCKET LEDGER · FEBRUARY 19</div>
          <button type="button" className="hud-btn" onClick={onClose}>
            CLOSE [Y / N / ESC]
          </button>
        </header>

        <div style={{ padding: '10px 18px', background: '#0e0e11', borderBottom: '1px solid rgba(236,230,216,0.16)' }}>
          <div className="tab-row">
            <button type="button" className={`tab-btn ${tab === 'notes' ? 'active' : ''}`} onClick={() => setTab('notes')}>
              CASE NOTES ({state.clues.length})
            </button>
            <button type="button" className={`tab-btn ${tab === 'log' ? 'active' : ''}`} onClick={() => setTab('log')}>
              STORY LOG ({state.storyLog.length})
            </button>
            <button type="button" className={`tab-btn ${tab === 'dossier' ? 'active' : ''}`} onClick={() => setTab('dossier')}>
              CHAPTER DOSSIER
            </button>
          </div>
        </div>

        <div className="ledger-spread">
          {tab === 'notes' && (
            <>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 8 }}>
                <strong style={{ fontFamily: 'var(--font-mono)', fontSize: 'calc(13px * var(--type-scale))', letterSpacing: '0.08em' }}>
                  {state.deductionConfirmed
                    ? 'CONTRADICTION LINKED IN OXBLOOD INK'
                    : selectedId
                      ? 'SELECT SECOND CLUE TO CROSS-REFERENCE'
                      : 'SELECT TWO CONTRADICTING CLUES TO LINK IN INK'}
                </strong>
                <img
                  src="./assets/cooked/scribbles/scribble_12_inkblot.webp"
                  alt=""
                  style={{ width: 34, height: 34, opacity: 0.72 }}
                />
              </div>

              {state.clues.length === 0 ? (
                <p style={{ marginTop: 18, fontStyle: 'italic', color: '#4c4841' }}>
                  Blank damp pages. Inspect Room 4A or open Mailbox 4A downstairs to gather physical evidence.
                </p>
              ) : (
                <div className="ledger-grid">
                  {state.clues.map((clue) => {
                    const isSel = selectedId === clue.id;
                    const isPart =
                      state.deductionConfirmed &&
                      (clue.id === 'desk_stub_2210' || clue.id === 'box4a_crane04_slip');
                    return (
                      <button
                        key={clue.id}
                        type="button"
                        className={`clue-card ${isSel ? 'selected' : ''} ${isPart ? 'confirmed' : ''}`}
                        onClick={() => handleClueTap(clue.id)}
                      >
                        <img src={clue.scribble} alt={clue.title} className="clue-scribble" />
                        <div>
                          <div className="clue-tag">{clue.tag}</div>
                          <div className="clue-title">{clue.title}</div>
                          <div className="clue-desc">{clue.summary}</div>
                        </div>
                      </button>
                    );
                  })}
                </div>
              )}

              {state.deductionConfirmed && (
                <div className="deduction-stamp" data-testid="deduction-confirmed">
                  <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                    <img
                      src="./assets/cooked/scribbles/scribble_03_crane.webp"
                      alt="Crane 04 Sketch"
                      style={{ width: 44, height: 44 }}
                    />
                    <div>
                      <strong style={{ fontFamily: 'var(--font-mono)', fontSize: 'calc(12.5px * var(--type-scale))', letterSpacing: '0.1em' }}>
                        DEDUCTION CONFIRMED · 22:10 FORGERY:
                      </strong>
                      <div>
                        The registry stub was razor-scraped AFTER Nadia wrote her Crane 04 slip. The Berth 14 main weigh gate is burned — mention this to Nadia on Channel 6.
                      </div>
                    </div>
                  </div>
                </div>
              )}
            </>
          )}

          {tab === 'log' && (
            <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
              {state.storyLog.length === 0 ? (
                <p style={{ fontStyle: 'italic', color: '#4c4841' }}>No spoken exchanges logged yet.</p>
              ) : (
                state.storyLog.map((e) => (
                  <div key={e.id} style={{ borderBottom: '1px dotted #bdb4a2', paddingBottom: 8 }}>
                    <div style={{ fontFamily: 'var(--font-mono)', fontSize: 'calc(12px * var(--type-scale))', color: '#8A2222', fontWeight: 700 }}>
                      {e.speaker}
                    </div>
                    <div style={{ marginTop: 2 }}>{e.line}</div>
                    {e.choiceLabel && (
                      <div style={{ marginTop: 3, fontStyle: 'italic', color: '#4d483f', fontSize: 'calc(13.5px * var(--type-scale))' }}>
                        {e.isSilence ? '— Held Silence' : `↳ ${e.choiceLabel}`}
                      </div>
                    )}
                  </div>
                ))
              )}
            </div>
          )}

          {tab === 'dossier' && (
            <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
              <div style={{ display: 'flex', gap: 12, alignItems: 'center' }}>
                <img src="./assets/cooked/scribbles/scribble_06_stairs.webp" alt="Stairwell" style={{ width: 52, height: 52 }} />
                <div>
                  <strong style={{ fontFamily: 'var(--font-mono)', letterSpacing: '0.08em' }}>CHAPTER 01 · THE ROOM &amp; THE STAIRS</strong>
                  <div style={{ fontSize: 'calc(14px * var(--type-scale))', color: '#423f39' }}>
                    Landlord Stance: {state.kowalStance ?? 'Unresolved'} · 22:10 Forgery:{' '}
                    {state.deductionConfirmed ? 'Confirmed' : 'Unlinked'} · 35mm Splices: {state.spliceCount}
                  </div>
                </div>
              </div>
              <button
                type="button"
                className="hud-btn"
                style={{ alignSelf: 'flex-start' }}
                onClick={() => {
                  onReplayChapter();
                  onClose();
                }}
              >
                RESTART CHAPTER 01
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
