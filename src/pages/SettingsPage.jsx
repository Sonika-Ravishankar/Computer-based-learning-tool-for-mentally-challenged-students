import React from "react";
import {
  Type,
  Eye,
  Volume2,
  MousePointer2,
  Check
} from "lucide-react";

import { useApp } from "../context/AppContext";
import { PageTitle } from "../components/UI";

export default function SettingsPage() {
  const { settings, setSettings } = useApp();

  const updateSetting = (key, value) => {
    setSettings((previous) => ({
      ...previous,
      [key]: value
    }));
  };

  return (
    <>
      <PageTitle
        eyebrow="ACCESSIBILITY"
        title="Make learning comfortable"
        description="Change these settings to make the learning space easier to use."
      />

      <div className="settings-list">
        <div className="setting-card">
          <div className="setting-icon lavender">
            <Type size={23} />
          </div>

          <div className="setting-content">
            <h3>Text size</h3>

            <p>
              Choose a comfortable text size.
            </p>

            <div className="setting-options">
              {["normal", "large", "largest"].map((size) => (
                <button
                  key={size}
                  className={
                    settings.font === size ? "selected" : ""
                  }
                  onClick={() => updateSetting("font", size)}
                >
                  {size === "normal"
                    ? "Normal"
                    : size === "large"
                    ? "Large"
                    : "Extra large"}

                  {settings.font === size && (
                    <Check size={16} />
                  )}
                </button>
              ))}
            </div>
          </div>
        </div>

        <div className="setting-card">
          <div className="setting-icon peach">
            <Eye size={23} />
          </div>

          <div className="setting-content">
            <h3>High contrast mode</h3>

            <p>
              Make text and backgrounds easier to see.
            </p>
          </div>

          <label className="switch">
            <input
              type="checkbox"
              checked={settings.contrast}
              onChange={(e) =>
                updateSetting("contrast", e.target.checked)
              }
            />

            <span className="switch-slider" />
          </label>
        </div>

        <div className="setting-card">
          <div className="setting-icon mint">
            <Volume2 size={23} />
          </div>

          <div className="setting-content">
            <h3>Audio support</h3>

            <p>
              Hear questions and learning instructions.
            </p>
          </div>

          <label className="switch">
            <input
              type="checkbox"
              checked={settings.audio}
              onChange={(e) =>
                updateSetting("audio", e.target.checked)
              }
            />

            <span className="switch-slider" />
          </label>
        </div>

        <div className="setting-card">
          <div className="setting-icon blue">
            <MousePointer2 size={23} />
          </div>

          <div className="setting-content">
            <h3>Simple navigation</h3>

            <p>
              Use a cleaner layout with fewer distractions.
            </p>
          </div>

          <label className="switch">
            <input
              type="checkbox"
              checked={settings.simple}
              onChange={(e) =>
                updateSetting("simple", e.target.checked)
              }
            />

            <span className="switch-slider" />
          </label>
        </div>
      </div>

      <div className="care-tip">
        <span>💜</span>

        <div>
          <strong>Your comfort matters</strong>

          <p>
            You can change these settings whenever you need.
            Choose what feels best for you.
          </p>
        </div>
      </div>
    </>
  );
}