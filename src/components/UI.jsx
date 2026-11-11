import React from "react";

export function PageTitle({
  eyebrow,
  title,
  description,
  action
}) {
  return (
    <div className="page-title">
      <div>
        <span className="eyebrow">{eyebrow}</span>
        <h1>{title}</h1>
        {description && <p>{description}</p>}
      </div>

      {action}
    </div>
  );
}

export function ProgressBar({
  value,
  color = "purple"
}) {
  return (
    <div
      className="progress-track"
      role="progressbar"
      aria-valuenow={value}
      aria-valuemin="0"
      aria-valuemax="100"
    >
      <span
        className={`progress-fill ${color}`}
        style={{
          width: `${Math.max(
            0,
            Math.min(100, value)
          )}%`
        }}
      />
    </div>
  );
}

export function StatCard({
  icon: Icon,
  label,
  value,
  note,
  color = "lavender"
}) {
  return (
    <div className="stat-card">
      <div className={`stat-icon ${color}`}>
        {Icon && <Icon size={21} />}
      </div>

      <div>
        <span>{label}</span>
        <strong>{value}</strong>
        <small>{note}</small>
      </div>
    </div>
  );
}