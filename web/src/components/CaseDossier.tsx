import React from 'react';
import type { GameState } from '../state/gameReducer';

interface CaseDossierProps {
  state: GameState;
  onReplay: () => void;
}

export const CaseDossier: React.FC<CaseDossierProps> = ({ state, onReplay }) => {
  const closingLine =
    state.berth14Route === 'coal_steps'
      ? 'Past the coughing stray toward the rusted coal steps behind Crane 04. This winter, Herman reaches the cold locker before midnight.'
      : 'Collar turned into blowing harbor sleet. The cranes of Berth 14 rise ahead in white ink.';

  return (
    <div className="dossier-overlay" data-testid="case-dossier">
      <div className="dossier-card">
        <div style={{ fontFamily: 'var(--font-mono)', fontSize: 'calc(12.5px * var(--type-scale))', letterSpacing: '0.16em', color: '#df6969', fontWeight: 700 }}>
          CHAPTER 01 COMPLETE · THE ROOM &amp; THE STAIRS
        </div>
        <h1 style={{ margin: '8px 0 6px', fontSize: 'calc(28px * var(--type-scale))', fontWeight: 400, letterSpacing: '0.14em' }}>
          BALLAST — CASE DOSSIER
        </h1>
        <p style={{ margin: '0 0 14px', fontStyle: 'italic', lineHeight: 1.5, color: '#ddd6c7', fontSize: 'calc(16px * var(--type-scale))' }}>
          {closingLine}
        </p>

        <div className="dossier-stat-grid">
          <div className="dossier-stat">
            <div className="clue-tag">MR. KOWAL STANCE</div>
            <div style={{ marginTop: 4 }}>{state.kowalStance ?? 'Direct'}</div>
          </div>
          <div className="dossier-stat">
            <div className="clue-tag">22:10 FORGERY LINKED</div>
            <div style={{ marginTop: 4 }}>{state.deductionConfirmed ? 'CONFIRMED (COAL STEPS)' : 'UNLINKED (QUAY ROAD)'}</div>
          </div>
          <div className="dossier-stat">
            <div className="clue-tag">CLUES RECOVERED</div>
            <div style={{ marginTop: 4 }}>{state.clues.length} / 4</div>
          </div>
          <div className="dossier-stat">
            <div className="clue-tag">35MM FILM SPLICES</div>
            <div style={{ marginTop: 4 }}>
              {state.spliceCount === 0 ? '0 · UNSEEN PASSAGE' : `${state.spliceCount} · CELLULOID RECURRENCE`}
            </div>
          </div>
        </div>

        <div style={{ display: 'flex', gap: 12, flexWrap: 'wrap', marginTop: 18 }}>
          <a
            href="./output/BALLAST_LEVEL1_STEAM_MASTER_PROMPT.pdf"
            target="_blank"
            rel="noreferrer"
            className="context-cta"
            style={{ textDecoration: 'none' }}
          >
            WISHLIST / STEAM PRODUCTION BIBLE
          </a>
          <button type="button" className="hud-btn" onClick={onReplay}>
            REPLAY CHAPTER 01
          </button>
        </div>
      </div>
    </div>
  );
};
