import { Link, useLocation } from "react-router-dom";

export default function Sidebar() {
  const location = useLocation();

  const linkStyle = (path: string) => ({
    display: "block",
    padding: "0.5rem 0.75rem",
    borderRadius: "0.375rem",
    backgroundColor: location.pathname === path ? "#020617" : "transparent",
    color: "#e5e7eb",
    fontSize: "0.9rem",
  });

  return (
    <aside
      style={{
        width: "16rem",
        backgroundColor: "#020617",
        color: "#e5e7eb",
        display: "flex",
        flexDirection: "column",
      }}
    >
      <div
        style={{
          padding: "1rem 1.5rem",
          borderBottom: "1px solid #1f2937",
          fontWeight: 600,
        }}
      >
        LaTeXify
      </div>
      <nav style={{ flex: 1, padding: "1rem 1.25rem", display: "grid", gap: "0.5rem" }}>
        <Link to="/" style={linkStyle("/")}>
          Dashboard
        </Link>
        <Link to="/new" style={linkStyle("/new")}>
          New Conversion
        </Link>
      </nav>
    </aside>
  );
}

