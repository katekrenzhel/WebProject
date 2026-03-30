import { useContext } from "react";
import { AuthContext } from "../context";
import { useNavigate } from "react-router-dom";

export default function Navbar() {
  const { logout } = useContext(AuthContext);
  const navigate = useNavigate();

  return (
    <div style={{ display: "flex", gap: 10, marginBottom: 20 }}>
      <button onClick={() => navigate("/tasks")}>Tasks</button>
      <button onClick={() => {
        logout();
        navigate("/");
      }}>
        Logout
      </button>
    </div>
  );
}