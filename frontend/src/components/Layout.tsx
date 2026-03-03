import { ReactNode } from "react";
import Sidebar from "./Sidebar";

export default function Layout({ children }: { children: ReactNode }) {
  return (
    <div style={{ display: "flex", height: "100vh", backgroundColor: "#020617" }}>
      <Sidebar />
      <main
        style={{
          flex: 1,
          backgroundColor: "#ffffff",
          color: "#0f172a",
          padding: "1.5rem 2rem",
          overflowY: "auto",
        }}
      >
        {children}
      </main>
    </div>
  );
}

