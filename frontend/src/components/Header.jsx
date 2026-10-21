import { Link, useNavigate } from "react-router-dom";


export default function Header() {
  const navigate = useNavigate();
  const isLoggedIn = Boolean(localStorage.getItem("access"));
  const handleLogout = async () => {
    const refresh = localStorage.getItem("refresh");

    try {
      if (refresh) {
        await fetch("/api/logout/", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({ refresh }),
        });
      }
    } catch (error) {
      console.error("Logout request failed:", error);
    } finally {
      localStorage.removeItem("access");
      localStorage.removeItem("refresh");
      navigate("/", { replace: true });
    }
  };

  return (
    <header className="header">
      <h2>AuthSystem</h2>

      <nav>
        {!isLoggedIn ? (
          <>
            <Link to="/">Welcome</Link>
            {" | "}
            <Link to="/login">Login</Link>
            {" | "}
            <Link to="/register">Register</Link>
          </>
        ) : (
          <>
            <Link to="/home">Home</Link>
            {" | "}
            <button onClick={handleLogout}>Logout</button>
          </>
        )}
      </nav>
    </header>
  );
}
