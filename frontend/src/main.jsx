import React, {useEffect, useState} from "react";
import {createRoot} from "react-dom/client";
import "./style.css";

const API = "http://127.0.0.1:8000/api/v1";
function App(){
  const [token,setToken]=useState(localStorage.getItem("dlmsToken")||"");
  const [username,setUsername]=useState("");
  const [password,setPassword]=useState("");
  const [section,setSection]=useState("patients");
  const [items,setItems]=useState([]);
  const [error,setError]=useState("");
  const [busy,setBusy]=useState(false);
  async function login(e){
    e.preventDefault(); setError(""); setBusy(true);
    try{
      const r=await fetch("http://127.0.0.1:8000/api/auth/token/",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({username,password})});
      if(!r.ok) throw new Error("Login failed. Check username and password.");
      const d=await r.json(); localStorage.setItem("dlmsToken",d.token); setToken(d.token);
    }catch(err){setError(err.message)} finally{setBusy(false)}
  }
  async function load(){
    setError("");
    try{
      const r=await fetch(`${API}/${section}/`,{headers:{Authorization:`Token ${token}`}});
      if(!r.ok) throw new Error(`Could not load ${section}. Check your account permissions.`);
      const d=await r.json(); setItems(d.results||d);
    }catch(err){setError(err.message)}
  }
  useEffect(()=>{if(token)load()},[token,section]);
  function logout(){localStorage.removeItem("dlmsToken");setToken("");setItems([])}
  if(!token) return <main className="login"><form onSubmit={login}><h1>Diagnostic Laboratory Management System</h1><p>Sign in with your DLMS account</p><label>Username<input value={username} onChange={e=>setUsername(e.target.value)} required/></label><label>Password<input type="password" value={password} onChange={e=>setPassword(e.target.value)} required/></label>{error&&<p className="error">{error}</p>}<button disabled={busy}>{busy?"Signing in...":"Sign in"}</button><small>API login uses your Django account credentials.</small></form></main>;
  const labels={patients:"Patients",doctors:"Doctors",tests:"Laboratory tests",orders:"Test orders",reports:"Diagnostic reports"};
  return <div className="shell"><header><div><h1>DLMS</h1><p>Diagnostic Laboratory Management System</p></div><button className="secondary" onClick={logout}>Sign out</button></header><nav>{Object.entries(labels).map(([k,v])=><button className={section===k?"active":""} key={k} onClick={()=>setSection(k)}>{v}</button>)}</nav><main><div className="heading"><h2>{labels[section]}</h2><button className="secondary" onClick={load}>Refresh</button></div>{error&&<p className="error">{error}</p>}{items.length===0?<p className="empty">No records to display.</p>:<div className="tablewrap"><table><thead><tr>{Object.keys(items[0]).filter(k=>!["id","linked_user","prepared_by","order","patient","test","doctor"].includes(k)).slice(0,7).map(k=><th key={k}>{k.replaceAll("_"," ")}</th>)}</tr></thead><tbody>{items.map((item,i)=><tr key={item.id||i}>{Object.keys(item).filter(k=>!["id","linked_user","prepared_by","order","patient","test","doctor"].includes(k)).slice(0,7).map(k=><td key={k}>{String(item[k]??"—")}</td>)}</tr>)}</tbody></table></div>}</main><footer>Educational demonstration only. Use fictional patient data.</footer></div>
}
createRoot(document.getElementById("root")).render(<App/>);
