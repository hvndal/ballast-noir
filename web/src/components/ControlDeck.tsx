import React from 'react';
import type { HotspotDef } from '../engine/tenementLayout';
import type { InputMode } from '../state/gameReducer';

interface ControlDeckProps {
  inputMode: InputMode;
  nearestHotspot: HotspotDef | null;
  concealed: boolean;
  onWalkLeft: (down: boolean) => void;
  onWalkRight: (down: boolean) => void;
  onCreepToggle: (down: boolean) => void;
  onInteract: () => void;
}

export const ControlDeck: React.FC<ControlDeckProps> = ({
  inputMode,
  nearestHotspot,
  concealed,
  onWalkLeft,
  onWalkRight,
  onCreepToggle,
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
        >
          ›
        </button>
        <button
          type="button"
          className="touch-pad"
          onPointerDown={() => onCreepToggle(true)}
          onPointerUp={() => onCreepToggle(false)}
          onPointerLeave={() => onCreepToggle(false)}
        >
          CREEP
        </button>
        <span className="input-hint-strip">
          {inputMode === 'gamepad'
            ? 'L-STICK WALK/STAIRS · LB CREEP'
            : 'A/D WALK/STAIRS · CLICK FLOOR · SHIFT CREEP'}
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
