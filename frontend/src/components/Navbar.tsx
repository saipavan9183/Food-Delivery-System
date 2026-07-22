import { Link } from "react-router-dom";

const Navbar = () => {
  const logo = new URL("../assets/logo.png", import.meta.url).href;
  return (
    <nav className="navbar">
      <div className="logo-section">
        <img src={logo} alt="Logo" className="logo" />
        <h2>Phoenix Delivery</h2>
      </div>

      <div className="nav-links">
        <Link to="/">Home</Link>
        <Link to="/login">Login</Link>
        <Link to="/register">Register</Link>
      </div>
    </nav>
  );
};

export default Navbar;