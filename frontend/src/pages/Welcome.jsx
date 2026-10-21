
import { Link } from "react-router-dom";

function Welcome() {
  return (
    <main className="welcome-page">
      <section className="welcome-container">
        <h1 className="welcome-title">Welcome to AuthSystem</h1>

        <p className="welcome-description">
          A simple and secure authentication system.
        </p>

        <div className="welcome-actions">
          <Link className="btn btn-primary" to="/login">
            Login
          </Link>

          <Link className="btn btn-secondary" to="/register">
            Create Account
          </Link>
        </div>
      </section>
    </main>
  );
}

export default Welcome;
