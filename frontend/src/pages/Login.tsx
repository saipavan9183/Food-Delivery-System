import { useState } from "react";
import { Link } from "react-router-dom";
import Button from "../components/Button";
import Input from "../components/Input";

const Login = () => {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  return (
    <div className="auth-page">
      <div className="auth-layout">
        <section className="auth-visual">
          <span className="eyebrow">QUICKBITE</span>
          <h1>Fresh meals. Fast checkout. Zero hassle.</h1>
          <p>
            Sign in to reorder your favorites, save your address, and track your
            next meal from kitchen to doorstep.
          </p>

          <div className="auth-benefits">
            <div>✔ Fast reordering</div>
            <div>✔ Secure payments</div>
            <div>✔ Real-time tracking</div>
          </div>
        </section>

        <section className="auth-card">
          <span className="auth-kicker">Welcome back</span>
          <h2>Login to continue</h2>
          <p className="auth-subtitle">Sign in to explore restaurants near you.</p>

          <form className="auth-form">
            <Input
              label="Email"
              type="email"
              placeholder="Enter your email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />

            <Input
              label="Password"
              type="password"
              placeholder="Enter your password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />

            <Button text="Login" type="submit" className="auth-submit" />
          </form>

          <p className="auth-footer">
            New to QuickBite? <Link to="/register">REGISTER</Link>
          </p>
        </section>
      </div>
    </div>
  );
};

export default Login;