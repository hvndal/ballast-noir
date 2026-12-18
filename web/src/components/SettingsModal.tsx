import React from 'react';
import type { AccessibilitySettings } from '../state/gameReducer';

interface SettingsModalProps {
  settings: AccessibilitySettings;
  drawCalls: number;
  onUpdate: (patch: Partial<AccessibilitySettings>) => void;
  onClose: () => void;
}

export const SettingsModal: React.FC<SettingsModalProps> = ({
  settings,
  drawCalls,
  onUpdate,
  onClose,
}) => {
  return (
    <div className="modal-overlay" data-testid="modal-settings" onClick={onClose}>
      <div className="modal-card" style={{ width: 'min(520px, 94vw)' }} onClick={(e) => e.stopPropagation()}>
        <header className="modal-header">
          <div className="modal-title">SETTINGS · ACCESSIBILITY &amp; ENGINE TELEMETRY</div>
          <button type="button" className="hud-btn" onClick={onClose}>
            CLOSE [ESC]
          </button>
        </header>
        <div style={{ padding: 18, display: 'flex', flexDirection: 'column', gap: 14 }}>
          <div>
            <div className="clue-tag" style={{ color: '#df6969', marginBottom: 6 }}>
              TEXT SCALE (STEAM DECK VERIFIED FLOOR &gt;= 13PX)
            </div>
            <div className="tab-row">
              {([1, 1.15, 1.3] as const).map((sc) => (
                <button
                  key={sc}
                  type="button"
                  className={`tab-btn ${settings.textScale === sc ? 'active' : ''}`}
                  onClick={() => onUpdate({ textScale: sc })}
                >
                  {Math.round(sc * 100)}%
                </button>
              ))}
            </div>
          </div>

          <label style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', cursor: 'pointer' }}>
            <span>Reduced Motion (Calms CLUT snow/flash &amp; bulb sway)</span>
            <input
              type="checkbox"
              checked={settings.reducedMotion}
              onChange={(e) => onUpdate({ reducedMotion: e.target.checked })}
            />
          </label>

          <label style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', cursor: 'pointer' }}>
            <span>Instant Text Reveal (Skip 52 cps typewriter delay)</span>
            <input
              type="checkbox"
              checked={settings.instantReveal}
              onChange={(e) => onUpdate({ instantReveal: e.target.checked })}
            />
          </label>

          <label style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', cursor: 'pointer' }}>
            <span>High-Contrast Ink UI (Solid #070709 plates &amp; crisp outlines)</span>
            <input
              type="checkbox"
              checked={settings.highContrast}
              onChange={(e) => onUpdate({ highContrast: e.target.checked })}
            />
          </label>

          <label style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', cursor: 'pointer' }}>
            <span>Noir Cello &amp; Procedural Foley Audio</span>
            <input
              type="checkbox"
              checked={settings.audioEnabled}
              onChange={(e) => onUpdate({ audioEnabled: e.target.checked })}
            />
          </label>

          <div style={{ borderTop: '1px solid rgba(236,230,216,0.16)', paddingTop: 10, fontFamily: 'var(--font-mono)', fontSize: 'calc(12.5px * var(--type-scale))', color: '#a8a296' }}>
            WEBGL2 2.5D CUTAWAY · ACTIVE DRAW CALLS: {drawCalls} (GATE &lt;= 28)
          </div>
        </div>
      </div>
    </div>
  );
};
