import Navbar from "../components/Navbar";
import Button from "../components/Button";
import { useNavigate } from "react-router-dom";

const hero = new URL("../assets/images/hero.png", import.meta.url).href;

const topRestaurants = [
  "Biryani Bliss",
  "Spice Route",
  "Green Bowl",
  "Dessert Studio",
];

const highlights = [
  "15 min average delivery",
  "500+ restaurants live",
  "Freshly prepared meals",
];

const Home = () => {
  const navigate = useNavigate();

  return (
    <div className="home-page">
      <Navbar />

      <section className="hero-section">
        <div className="hero-copy">
          <span className="eyebrow">Your everyday food delivery partner</span>
          <h1>YOU CRAVE! WE SERVE!</h1>
          <p>
            Explore the best local restaurants, order your favorites, and enjoy
            a seamless food delivery experience powered by QUICKBITE.
          </p>

          <div className="hero-actions">
            <Button text="Login" onClick={() => navigate("/login")} />
            <Button text="REGISTER" onClick={() => navigate("/register")} />
          </div>

          <div className="hero-stats">
            {highlights.map((item) => (
              <div key={item} className="stat-chip">
                {item}
              </div>
            ))}
          </div>
        </div>

        <div className="hero-visual">
          <img src={hero} alt="Food delivery hero banner" />

          <div className="floating-card floating-card-top">
            <strong>4.8/5</strong>
            <span>Customer love</span>
          </div>

          <div className="floating-card floating-card-bottom">
            <strong>Popular now</strong>
            <span>{topRestaurants[0]}</span>
          </div>
        </div>
      </section>

      <section className="restaurant-strip">
        {topRestaurants.map((restaurant) => (
          <div key={restaurant} className="restaurant-pill">
            {restaurant}
          </div>
        ))}
      </section>
    </div>
  );
};

export default Home;