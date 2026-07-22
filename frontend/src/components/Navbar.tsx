import { Link } from "react-router-dom";

const Navbar = () => {
  const logo = new URL("../assets/images/logo.png", import.meta.url).href;

  return (
    <nav className="navbar">
      <div className="logo-section">
        <img src={logo} alt="QUICKBITE logo" className="logo" />
        <h2>
          <span className="brand-quick">Quick</span>
          <span className="brand-bite">Bite</span>
        </h2>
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