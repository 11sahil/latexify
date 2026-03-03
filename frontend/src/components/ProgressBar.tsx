const steps = ["PENDING", "PROCESSING", "QA", "READY"] as const;

const labels: Record<string, string> = {
  PENDING: "Upload",
  PROCESSING: "Converting / Compiling",
  QA: "QA",
  READY: "Done",
  FAILED: "Failed",
};

export default function ProgressBar({ status }: { status: string }) {
  const currentIndex = steps.indexOf(status as any);

  return (
    <div style={{ display: "flex", alignItems: "center", gap: "0.4rem", marginTop: "0.5rem" }}>
      {steps.map((step, idx) => {
        const active = currentIndex >= 0 && idx <= currentIndex;
        return (
          <div key={step} style={{ display: "flex", alignItems: "center" }}>
            <div
              style={{
                width: 10,
                height: 10,
                borderRadius: "999px",
                backgroundColor: active ? "#22c55e" : "#e5e7eb",
              }}
            />
            <span style={{ marginLeft: 4, fontSize: 11, color: "#64748b" }}>
              {labels[step]}
            </span>
            {idx < steps.length - 1 && (
              <div
                style={{
                  width: 32,
                  height: 2,
                  marginInline: 4,
                  backgroundColor: "#e5e7eb",
                }}
              />
            )}
          </div>
        );
      })}
      {status === "FAILED" && (
        <span style={{ marginLeft: 8, fontSize: 11, color: "#dc2626" }}>Failed</span>
      )}
    </div>
  );
}

