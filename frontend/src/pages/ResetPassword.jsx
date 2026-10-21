import { useState } from "react";
import { Link,useNavigate, useSearchParams } from "react-router-dom";

export default function ResetPassword() {
  const [password, setPassword] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const navigate = useNavigate();
  const [searchParam] = useSearchParams();

  const uid = searchParam.get("uid");
  const token = searchParam.get("token");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);
    setMessage("");

    try {
      const response = await fetch(
        `/api/reset-password/`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            uid,
            token,
            new_password: password,
          }),
        },
      );

      const data =await response.json();

      if (!response.ok) {
        setError(
          Object.values(data).flat().join(" ") || "Unable to reset password.",
        );
        return;
      }

      setMessage(data.message || "Password reset successfully.");
      setTimeout(() => navigate("/login"), 1500);
    } catch {
      setError("Cannot connect to the server. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="auth-page">
      <section className="auth-container">
        <h1 className="auth-title">Reset Password</h1>

        <form className="auth-form" onSubmit={handleSubmit}>
          <label htmlFor="password">New password</label>

          <input
            id="password"
            className="form-input"
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            autoComplete="new-password"
            required
          />

          {message && <p className="form-success">{message}</p>}
          {error && <p className="form-error">{error}</p>}

          <button
            className="btn btn-primary"
            type="submit"
            disabled={loading || !uid || !token}
          >
            {loading ? "Resetting..." : "Reset Password"}
          </button>
        </form>

        {!uid || !token ? (
          <p className="form-error">The reset link is incomplete or invalid.</p>
        ) : null}

        <p className="auth-footer">
          Remember your password? <Link to="/login">Login</Link>
        </p>
      </section>
    </main>
  );
}
