import React, { useState } from "react";
import "./Register.css";

export default function Register() {
  const [form, setForm] = useState({
    userName: "",
    firstName: "",
    lastName: "",
    email: "",
    password: ""
  });

  const [message, setMessage] = useState("");

  const updateField = (event) => {
    setForm({
      ...form,
      [event.target.name]: event.target.value
    });
  };

  const register = async (event) => {
    event.preventDefault();

    try {
      const response = await fetch("/djangoapp/register", {
        method: "POST",
        credentials: "same-origin",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(form)
      });

      const data = await response.json();

      if (data.status === "Authenticated") {
        sessionStorage.setItem("username", data.userName);
        window.location.href = "/";
      } else {
        setMessage(data.message || "Registration failed.");
      }
    } catch (error) {
      setMessage("Unable to connect to the server.");
    }
  };

  return (
    <div style={{maxWidth: "450px", margin: "40px auto", padding: "20px"}}>
      <h2>Register</h2>

      <form onSubmit={register}>
        {[
          ["userName", "Username", "text"],
          ["firstName", "First Name", "text"],
          ["lastName", "Last Name", "text"],
          ["email", "Email", "email"],
          ["password", "Password", "password"]
        ].map(([name, label, type]) => (
          <div key={name} style={{marginBottom: "15px"}}>
            <label htmlFor={name}>{label}</label>
            <input
              id={name}
              name={name}
              type={type}
              value={form[name]}
              onChange={updateField}
              required
              style={{display: "block", width: "100%", padding: "10px"}}
            />
          </div>
        ))}

        <button type="submit">Register</button>

        <p role="status">{message}</p>
        <a href="/login">Already registered? Login</a>
      </form>
    </div>
  );
}
