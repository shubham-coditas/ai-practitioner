import { Link } from 'react-router-dom';

export function ForbiddenPage() {
  return (
    <main className="auth-page">
      <div className="card auth-card">
        <div className="card__body">
          <h1 className="card__title">You don’t have access</h1>
          <p>Ask an administrator if you need this page.</p>
          <Link className="btn btn--secondary" to="/">Back to home</Link>
        </div>
      </div>
    </main>
  );
}
