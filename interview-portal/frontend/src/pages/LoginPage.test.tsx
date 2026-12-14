import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { LoginPage } from './LoginPage';

const login = vi.fn();
vi.mock('@/auth/AuthProvider', () => ({ useAuth: () => ({ session: null, login }) }));

it('validates required fields before calling the API', async () => {
  render(<MemoryRouter><LoginPage /></MemoryRouter>);
  await userEvent.click(screen.getByRole('button', { name: /sign in/i }));
  expect(await screen.findByText('Enter your email')).toBeInTheDocument();
  expect(login).not.toHaveBeenCalled();
});

it('submits valid credentials', async () => {
  login.mockResolvedValue(undefined);
  render(<MemoryRouter><LoginPage /></MemoryRouter>);
  await userEvent.type(screen.getByLabelText('Email'), 'a@b.co');
  await userEvent.type(screen.getByLabelText('Password'), 'secret');
  await userEvent.click(screen.getByRole('button', { name: /sign in/i }));
  expect(login).toHaveBeenCalledWith('a@b.co', 'secret');
});
