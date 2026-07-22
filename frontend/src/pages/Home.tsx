import Navbar from "../components/Navbar";
import Button from "../components/Button";
import { useNavigate } from "react-router-dom";

const hero = new URL("../assets/hero.png", import.meta.url).href;

const Home = () => {
  const navigate = useNavigate();

  return (
    <>
      <Navbar />

      <section className="hero">

        <div className="hero-left">

          <h1>Delicious Food Delivered Fast</h1>

          <p>
            Order your favourite meals from the best restaurants
            and get them delivered to your doorstep.
          </p>

          <div className="hero-buttons">

            <Button
              text="Login"
              onClick={() => navigate("/login")}
            />

            <Button
              text="Register"
              onClick={() => navigate("/register")}
            />

          </div>

        </div>

        <div className="hero-right">
          <img src={hero} alt="Food Delivery" />
        </div>

      </section>
    </>
  );
};

export default Home;