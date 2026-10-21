import { useState } from "react";
import { Link ,useLocation ,useNavigate } from "react-router-dom";

export default function VerifyOtp() {
    const[otp,setOtp]=useState('');
    const[error,setError]=useState('');
    const[loading,setLoading]=useState(false);

    const navigate=useNavigate();
    const location=useLocation();

    const email=location.state?.email || " ";

    const handleSubmit=async(e)=>{
        e.preventDefault()
        setError('')
        setLoading(true)

        try{
            const response=await fetch(`/api/verify-otp/`,{
                method:'POST',
                headers:{
                    'Content-type':'application/json',
                },
                body:JSON.stringify({email,otp}),
            });

            const data=await response.json()

            if(!response.ok){
                setError(
                    Object.values(data).flat().join(' ') || "OTP verification failed." 
                )
                return
            }

            navigate('/login')

        }catch{
            setError("Cannot connect to the server. Please try again.");
        }finally{
            setLoading(false)
        }
    }

  return (
    <main className="auth-page">
      <section className="auth-container">
        <h1 className="auth-title">Verify Your Email</h1>

        <p className="auth-description">
          Enter the OTP sent to {email || "your email"}.
        </p>

        <form className="auth-form" onSubmit={handleSubmit}>
          <label htmlFor="otp">Email OTP</label>

          <input
            id="otp"
            className="form-input"
            type="text"
            name="otp"
            value={otp}
            onChange={(e) => setOtp(e.target.value)}
            maxLength={6}
            pattern="[0-9]{6}"
            inputMode="numeric"
            required
          />

          {error && <p className="form-error">{error}</p>}

          <button
            className="btn btn-primary"
            type="submit"
            disabled={loading || !email}
          >
            {loading ? "Verifying..." : "Verify Email"}
          </button>
        </form>

        {!email && (
          <p className="form-error">
            Registration email not found. Please register again.
          </p>
        )}

        <p className="auth-footer">
          Already verified? <Link to="/login">Login</Link>
        </p>
      </section>
    </main>
  );
}
