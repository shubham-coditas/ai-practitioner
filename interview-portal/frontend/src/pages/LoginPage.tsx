import { zodResolver } from '@hookform/resolvers/zod';
import { useState } from 'react';
import { useForm } from 'react-hook-form';
import { Navigate, useLocation, useNavigate } from 'react-router-dom';
import { z } from 'zod';
import { ApiError } from '@/api/client';
import { useAuth } from '@/auth/AuthProvider';

const schema = z.object({
  email: z.string().min(1, 'Enter your email').email('Enter a valid email'),
  password: z.string().min(1, 'Enter your password'),
});
type Values = z.infer<typeof schema>;

const MESSAGES: Record<string, string> = {
  INVALID_CREDENTIALS: 'Email or password is incorrect.',
  ACCOUNT_LOCKED: 'Too many attempts. Try again in a few minutes.',
};

export function LoginPage() {
  const { session, login } = useAuth();
  const navigate = useNavigate();
  const from = (useLocation().state as { from?: string } | null)?.from ?? '/';
  const [formError, setFormError] = useState<string | null>(null);
  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<Values>({ resolver: zodResolver(schema) });

  if (session) return <Navigate to="/" replace />;

  const onSubmit = handleSubmit(async ({ email, password }) => {
    setFormError(null);
    try {
      await login(email, password);
      navigate(from, { replace: true });
    } catch (e) {
      setFormError(e instanceof ApiError ? (MESSAGES[e.body.code] ?? e.body.message) : 'Network error. Try again.');
    }
  });

  return (
    <main className="auth-page">
      <form className="card auth-card" onSubmit={onSubmit} noValidate aria-labelledby="login-title">
        <div className="card__body">
          <h1 id="login-title" className="card__title">Sign in</h1>
          {formError && (
            <div className="alert alert--error" role="alert">
              {formError}
            </div>
          )}
          <div className="field">
            <label className="field__label" htmlFor="email">Email</label>
            <input id="email" className="input" type="email" autoComplete="username"
              aria-invalid={!!errors.email} {...register('email')} />
            {errors.email && <span className="field__error" style={{ display: 'block' }}>{errors.email.message}</span>}
          </div>
          <div className="field">
            <label className="field__label" htmlFor="password">Password</label>
            <input id="password" className="input" type="password" autoComplete="current-password"
              aria-invalid={!!errors.password} {...register('password')} />
            {errors.password && <span className="field__error" style={{ display: 'block' }}>{errors.password.message}</span>}
          </div>
          <button className="btn btn--primary btn--lg" type="submit" disabled={isSubmitting}>
            {isSubmitting ? 'Signing in…' : 'Sign in'}
          </button>
        </div>
      </form>
    </main>
  );
}
