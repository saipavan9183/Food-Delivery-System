import { useState } from "react";
import { Link } from "react-router-dom";
import Button from "../components/Button";
import Input from "../components/Input";

const Register = () => {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  return (
    <div className="auth-page">
      <div className="auth-layout">
        <section className="auth-visual">
          <span className="eyebrow">Join QuickBite</span>
          <h1>Build your account and start ordering in minutes.</h1>
          <p>
            Create an account to discover trending restaurants, save addresses,
            and receive personalized food recommendations.
          </p>

          <div className="auth-benefits">
            <div>✔ Personalized recommendations</div>
            <div>✔ Exclusive offers</div>
            <div>✔ Seamless checkout</div>
          </div>
        </section>

        <section className="auth-card">
          <span className="auth-kicker">REGISTER</span>
          <h2>Sign up for free</h2>
          <p className="auth-subtitle">Start your food journey with Phoenix.</p>

          <form className="auth-form">
            <Input
              label="Full Name"
              type="text"
              placeholder="Enter your full name"
              value={name}
              onChange={(e) => setName(e.target.value)}
            />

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
              placeholder="Create a password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />

            <Button text="REGISTER" type="submit" className="auth-submit" />
          </form>

          <p className="auth-footer">
            Already a member? <Link to="/login">Login</Link>
          </p>
        </section>
      </div>
    </div>
  );
};

export default Register;