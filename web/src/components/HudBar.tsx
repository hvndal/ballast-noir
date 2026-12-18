import React from 'react';

interface HudBarProps {
  zoneLabel: string;
  leadText: string;
  ledgerReady: boolean;
  clueCount: number;
  audioEnabled: boolean;
  inputMode: 'kbm' | 'gamepad' | 'touch';
  onOpenLedger: () => void;
  onToggleAudio: () => void;
  onOpenSettings: () => void;
}

export const HudBar: React.FC<HudBarProps> = ({
  zoneLabel,
  leadText,
  ledgerReady,
  clueCount,
  audioEnabled,
  inputMode,
  onOpenLedger,
  onToggleAudio,
  onOpenSettings,
}) => {
  const ledgerKey = inputMode === 'gamepad' ? 'Y' : 'N';
  return (
    <header className="hud-bar" data-testid="hud-bar">
      <div className="hud-group">
        <div className="zone-badge">{zoneLabel}</div>
        <div className="lead-bar" title={leadText}>
          LEAD: {leadText}
        </div>
      </div>
      <div className="hud-group">
        <button type="button" className="hud-btn" onClick={onOpenLedger} data-testid="btn-ledger">
          {ledgerReady && <span className="ready-dot" aria-label="Clues ready to deduce" />}
          LEDGER ({clueCount}) [{ledgerKey}]
        </button>
        <button type="button" className="hud-btn" onClick={onToggleAudio}>
          {audioEnabled ? 'AUDIO ON' : 'MUTED'}
        </button>
        <button type="button" className="hud-btn" onClick={onOpenSettings}>
          SETTINGS
        </button>
      </div>
    </header>
  );
};
