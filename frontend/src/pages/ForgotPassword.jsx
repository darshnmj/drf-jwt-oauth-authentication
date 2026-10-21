import { useState } from "react";
import { Link } from "react-router-dom";

export default function ForgotPassword() {
    const[email,setEmail]=useState('')
    const[error,setError]=useState('')
    const[message,setMessage]=useState('')
    const[loading,setLoading]=useState(false)



    const handleSubmit=async(e)=>{
        e.preventDefault()
        setError('')
        setMessage('')
        setLoading(true)

        try{
            const response=await fetch('/api/forgot-password/',{
                method:'POST',
                headers:{
                    "Content-Type": "application/json",
                },
                body:JSON.stringify({email}),
            })

            const data=await response.json();

            if(!response.ok){
                setError(
                    Object.values(data).flat().join(' ') || "Unable to process your request."
                )
                return ;
            }

            setMessage(
                data.message || "If the account exists, password-reset instructions will be sent."
            )

        }catch{
            setError("Cannot connect to the server. Please try again.");
        }finally{
            setLoading(false)
        }
        
    }


  
  return (
    <main className="auth-page">
      <section className="auth-container">
        <h1 className="auth-title">Forgot Password?</h1>

        <p className="auth-description">
          Enter your email to request a password-reset link.
        </p>

        <form className="auth-form" onSubmit={handleSubmit}>
          <label htmlFor="email">Email</label>

          <input
            id="email"
            className="form-input"
            type="email"
            name="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />

          {message && <p className="form-success">{message}</p>}
          {error && <p className="form-error">{error}</p>}

          <button className="btn btn-primary" type="submit" disabled={loading}>
            {loading ? "Sending..." : "Send Reset Link"}
          </button>
        </form>

        <p className="auth-footer">
          Remember your password? <Link to="/login">Login</Link>
        </p>
      </section>
    </main>
  );
}
