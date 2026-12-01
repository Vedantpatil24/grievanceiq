import React, { useState } from 'react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';
import {
  Building2, Lock, Mail, Eye, EyeOff, UserPlus, LogIn,
  AlertCircle, CheckCircle, ChevronRight, Shield, Landmark, Globe,
  KeyRound, ShieldCheck
} from 'lucide-react';
import { useLanguage } from '../context/LanguageContext';
import { setAuthToken, setAuthUser, clearAuth } from '../utils/authStorage';

export default function Login() {
  const navigate = useNavigate();
  const { lang, changeLanguage, t } = useLanguage();

  const [loginRole, setLoginRole] = useState('customer');
  const [customerMode, setCustomerMode] = useState('signin');

  const [email, setEmail] = useState('');
  const [fullName, setFullName] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [showPass, setShowPass] = useState(false);
  const [showConfirmPass, setShowConfirmPass] = useState(false);

  // Two-Factor Authentication (2FA) States
  const [mfaStep, setMfaStep] = useState(false);
  const [preAuthToken, setPreAuthToken] = useState('');
  const [totpCode, setTotpCode] = useState('');
  const [mfaUser, setMfaUser] = useState(null);

  const [loading, setLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState(null);
  const [successMsg, setSuccessMsg] = useState(null);

  const handleRoleChange = (role) => {
    setLoginRole(role);
    setMfaStep(false);
    setPreAuthToken('');
    setTotpCode('');
    setMfaUser(null);
    setErrorMsg(null);
    setSuccessMsg(null);
    setEmail('');
    setPassword('');
    setConfirmPassword('');
    setFullName('');
  };

  const handleSignIn = async (e) => {
    e.preventDefault();
    setLoading(true);
    setErrorMsg(null);
    setSuccessMsg(null);

    const formData = new URLSearchParams();
    formData.append('username', email.trim());
    formData.append('password', password);

    try {
      const res = await axios.post('/api/auth/login', formData, {
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
      });

      // Handle Two-Factor Authentication Prompt
      if (res.data.mfa_required) {
        setMfaStep(true);
        setPreAuthToken(res.data.pre_auth_token);
        setMfaUser(res.data.user);
        setErrorMsg(null);
        return;
      }

      const user = res.data.user;
      setAuthToken(res.data.access_token);
      setAuthUser(user);

      const role = (user.role || '').toUpperCase();

      if (loginRole === 'admin') {
        if (role !== 'ADMIN' && role !== 'BANK_ADMIN' && role !== 'OFFICER' && role !== 'STAFF') {
          setErrorMsg(lang === 'hi' ? 'पहुंच अस्वीकृत। यह खाता बैंक स्टाफ विशेषाधिकार नहीं रखता।' : 'Access denied. This account does not have staff privileges.');
          clearAuth();
          return;
        }
        navigate((role === 'ADMIN' || role === 'BANK_ADMIN') ? '/admin' : '/employee');
      } else {
        if (role !== 'CUSTOMER' && role !== 'USER') {
          setErrorMsg(lang === 'hi' ? 'यह ईमेल स्टाफ खाते से संबद्ध है। कृपया "स्टाफ लॉगिन" टैब का उपयोग करें।' : 'This email belongs to a staff account. Please use the "Staff Login" tab.');
          clearAuth();
          return;
        }
        navigate('/submit');
      }
    } catch (err) {
      setErrorMsg(err.response?.data?.detail || (lang === 'hi' ? 'अमान्य क्रेडेंशियल। कृपया ईमेल और पासवर्ड की जांच करें।' : 'Invalid credentials. Please check your email and password.'));
    } finally {
      setLoading(false);
    }
  };

  const handleMfaVerify = async (e) => {
    e.preventDefault();
    if (!totpCode.trim()) {
      setErrorMsg('Please enter your 6-digit TOTP code or emergency backup code.');
      return;
    }
    setLoading(true);
    setErrorMsg(null);

    try {
      const res = await axios.post('/api/auth/mfa/verify', {
        pre_auth_token: preAuthToken,
        totp_code: totpCode.trim()
      });

      const user = res.data.user;
      setAuthToken(res.data.access_token);
      setAuthUser(user);

      const role = (user.role || '').toUpperCase();
      if (role === 'ADMIN' || role === 'BANK_ADMIN') {
        navigate('/admin');
      } else if (role === 'OFFICER' || role === 'STAFF') {
        navigate('/employee');
      } else {
        navigate('/submit');
      }
    } catch (err) {
      setErrorMsg(err.response?.data?.detail || 'Invalid 2FA code. Please verify the 6 digits from your Authenticator app or enter a valid backup code.');
    } finally {
      setLoading(false);
    }
  };

  const handleSignUp = async (e) => {
    e.preventDefault();
    setLoading(true);
    setErrorMsg(null);
    setSuccessMsg(null);

    if (password !== confirmPassword) {
      setErrorMsg(lang === 'hi' ? 'पासवर्ड मेल नहीं खा रहे हैं। कृपया पुनः दर्ज करें।' : 'Passwords do not match. Please re-enter.');
      setLoading(false);
      return;
    }
    if (password.length < 6) {
      setErrorMsg(lang === 'hi' ? 'पासवर्ड कम से कम 6 अक्षरों का होना चाहिए।' : 'Password must be at least 6 characters.');
      setLoading(false);
      return;
    }

    try {
      await axios.post('/api/auth/register', {
        email: email.trim().toLowerCase(),
        password,
        full_name: fullName.trim() || undefined,
      });

      setSuccessMsg(
        lang === 'hi' ? 'खाता सफलतापूर्वक बनाया गया! कृपया लॉगिन करें।' :
        lang === 'mr' ? 'खाते यशस्वीरित्या तयार केले! कृपया लॉगिन करा.' :
        'Account created successfully! Please log in with your credentials.'
      );
      setCustomerMode('signin');
      setPassword('');
      setConfirmPassword('');
    } catch (err) {
      setErrorMsg(err.response?.data?.detail || (lang === 'hi' ? 'पंजीकरण विफल। यह ईमेल पहले से पंजीकृत हो सकता है।' : 'Registration failed. Email may already be registered.'));
    } finally {
      setLoading(false);
    }
  };

  // ─── Styles ──────────────────────────────────────────────────────────────
  const pageStyle = {
    minHeight: '100vh',
    display: 'flex',
    background: 'linear-gradient(135deg, #091e33 0%, #0a2540 50%, #0f3460 100%)',
    fontFamily: "'Inter', system-ui, sans-serif",
    position: 'relative'
  };

  const leftPanelStyle = {
    flex: '1 1 0%',
    display: 'flex',
    flexDirection: 'column',
    justifyContent: 'center',
    padding: '60px 64px',
    color: 'white',
  };

  const rightPanelStyle = {
    flex: '0 0 460px',
    background: '#ffffff',
    display: 'flex',
    flexDirection: 'column',
    justifyContent: 'center',
    padding: '48px 44px',
    boxShadow: '-8px 0 40px rgba(0,0,0,0.25)',
    position: 'relative'
  };

  const inputStyle = {
    width: '100%',
    padding: '11px 14px 11px 40px',
    border: '1.5px solid #d1d5db',
    borderRadius: '8px',
    fontSize: '0.9rem',
    outline: 'none',
    transition: 'border-color 0.2s',
    boxSizing: 'border-box',
    background: '#fafafa',
  };

  const labelStyle = {
    display: 'block',
    fontWeight: '600',
    fontSize: '0.82rem',
    color: '#374151',
    marginBottom: '5px',
    textTransform: 'uppercase',
    letterSpacing: '0.04em',
  };

  const btnPrimary = {
    width: '100%',
    padding: '13px',
    background: 'linear-gradient(135deg, #1e40af, #2563eb)',
    color: 'white',
    border: 'none',
    borderRadius: '8px',
    fontWeight: '700',
    fontSize: '0.95rem',
    cursor: loading ? 'not-allowed' : 'pointer',
    opacity: loading ? 0.7 : 1,
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    gap: '8px',
    letterSpacing: '0.01em',
    transition: 'all 0.2s',
    marginTop: '6px',
  };

  const tabBtnStyle = (active) => ({
    flex: 1,
    padding: '10px',
    border: 'none',
    borderBottom: active ? '2px solid #1e40af' : '2px solid transparent',
    background: 'transparent',
    fontWeight: active ? '700' : '500',
    color: active ? '#1e40af' : '#6b7280',
    fontSize: '0.875rem',
    cursor: 'pointer',
    transition: 'all 0.15s',
  });

  return (
    <div style={pageStyle}>
      {/* ── Top-Right Language Switcher Floating Badge ────────────────────── */}
      <div style={{ position: 'absolute', top: '20px', right: '20px', zIndex: 10, display: 'flex', alignItems: 'center', gap: '8px', background: 'rgba(15, 23, 42, 0.85)', backdropFilter: 'blur(8px)', padding: '6px 12px', borderRadius: '20px', border: '1px solid rgba(255,255,255,0.2)' }}>
        <Globe size={16} color="#c8a04a" />
        <select
          value={lang}
          onChange={(e) => changeLanguage(e.target.value)}
          style={{
            background: 'transparent',
            color: '#f8fafc',
            border: 'none',
            fontSize: '0.82rem',
            fontWeight: '600',
            cursor: 'pointer',
            outline: 'none'
          }}
        >
          <option value="en" style={{ background: '#0f172a', color: '#fff' }}>English</option>
            <option value="hi" style={{ background: '#0f172a', color: '#fff' }}>हिंदी (Hindi)</option>
            <option value="mr" style={{ background: '#0f172a', color: '#fff' }}>मराठी (Marathi)</option>
                                </select>
      </div>

      {/* ── LEFT: Branding Panel ───────────────────────────────────────── */}
      <div style={leftPanelStyle}>
        {/* Logo */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '14px', marginBottom: '56px' }}>
          <div style={{ background: '#c8a04a', borderRadius: '12px', padding: '12px' }}>
            <Building2 size={28} color="white" />
          </div>
          <div>
            <div style={{ fontSize: '1.6rem', fontWeight: '800', letterSpacing: '-0.02em' }}>
              Grievance<span style={{ color: '#c8a04a' }}>IQ</span>
            </div>
            <div style={{ fontSize: '0.72rem', color: '#94a3b8', fontWeight: '600', textTransform: 'uppercase', letterSpacing: '0.1em' }}>
              {t('login_portal_title')}
            </div>
          </div>
        </div>

        {/* Headline */}
        <div style={{ maxWidth: '460px' }}>
          <div style={{ fontSize: '0.8rem', fontWeight: '700', color: '#c8a04a', textTransform: 'uppercase', letterSpacing: '0.1em', marginBottom: '14px', display: 'flex', alignItems: 'center', gap: '8px' }}>
            <Landmark size={14} /> {t('login_rbi_badge')}
          </div>
          <h1 style={{ fontSize: '2.6rem', fontWeight: '800', lineHeight: '1.2', margin: '0 0 18px 0', letterSpacing: '-0.03em' }}>
            {t('login_hero_line1')}<br />
            <span style={{ color: '#93c5fd' }}>{t('login_hero_line2')}</span>
          </h1>
          <p style={{ color: '#94a3b8', fontSize: '1rem', lineHeight: '1.65', margin: '0 0 40px 0' }}>
            {t('login_hero_desc')}
          </p>

          {/* Feature pills */}
          {[
            { icon: '🔒', text: t('login_feat_1') },
            { icon: '⚡', text: t('login_feat_2') },
            { icon: '📄', text: t('login_feat_3') },
            { icon: '🌐', text: t('login_feat_4') },
          ].map((f, i) => (
            <div key={i} style={{ display: 'flex', alignItems: 'center', gap: '12px', padding: '10px 16px', background: 'rgba(255,255,255,0.06)', borderRadius: '8px', marginBottom: '10px', border: '1px solid rgba(255,255,255,0.08)' }}>
              <span style={{ fontSize: '1.1rem' }}>{f.icon}</span>
              <span style={{ color: '#cbd5e1', fontSize: '0.875rem', fontWeight: '500' }}>{f.text}</span>
            </div>
          ))}
        </div>

        {/* Bottom notice */}
        <div style={{ marginTop: '48px', paddingTop: '24px', borderTop: '1px solid rgba(255,255,255,0.1)', color: '#94a3b8', fontSize: '0.78rem' }}>
          <Shield size={12} style={{ verticalAlign: 'middle', marginRight: '6px' }} />
          {t('login_rbi_scheme')}
        </div>
      </div>

      {/* ── RIGHT: Auth Panel ─────────────────────────────────────────────── */}
      <div style={rightPanelStyle}>
        {/* Header */}
        <div style={{ marginBottom: '28px' }}>
          <h2 style={{ fontSize: '1.45rem', fontWeight: '800', color: '#0f172a', margin: '0 0 6px 0' }}>
            {mfaStep
              ? 'Two-Factor Authentication'
              : (loginRole === 'customer'
                ? (customerMode === 'signup' ? t('login_create_acc') : t('login_welcome_back'))
                : t('login_staff_title'))}
          </h2>
          <p style={{ color: '#6b7280', fontSize: '0.875rem', margin: 0 }}>
            {mfaStep
              ? 'Enter your 6-digit TOTP code or emergency backup code to proceed.'
              : (loginRole === 'customer'
                ? (customerMode === 'signup' ? t('login_register_subtitle') : t('login_cust_subtitle'))
                : t('login_staff_subtitle'))}
          </p>
        </div>

        {/* Alerts */}
        {errorMsg && (
          <div style={{ display: 'flex', gap: '10px', alignItems: 'flex-start', background: '#fef2f2', border: '1px solid #fecaca', borderRadius: '8px', padding: '12px 14px', marginBottom: '16px' }}>
            <AlertCircle size={16} color="#dc2626" style={{ marginTop: '1px', flexShrink: 0 }} />
            <span style={{ color: '#991b1b', fontSize: '0.85rem', lineHeight: '1.4' }}>{errorMsg}</span>
          </div>
        )}
        {successMsg && (
          <div style={{ display: 'flex', gap: '10px', alignItems: 'center', background: '#f0fdf4', border: '1px solid #bbf7d0', borderRadius: '8px', padding: '12px 14px', marginBottom: '16px' }}>
            <CheckCircle size={16} color="#16a34a" />
            <span style={{ color: '#166534', fontSize: '0.85rem' }}>{successMsg}</span>
          </div>
        )}

        {/* ── MFA 2FA PROMPT CARD ── */}
        {mfaStep ? (
          <form onSubmit={handleMfaVerify} style={{ marginTop: '10px' }}>
            <div style={{ background: '#f8fafc', border: '1px solid #e2e8f0', borderRadius: '12px', padding: '16px', marginBottom: '18px' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px', color: '#1e40af', fontWeight: '700', fontSize: '0.9rem', marginBottom: '4px' }}>
                <Shield size={16} />
                <span>Security Verification Required</span>
              </div>
              <p style={{ margin: '0 0 10px 0', fontSize: '0.82rem', color: '#475569', lineHeight: '1.4' }}>
                Signed in as <strong>{mfaUser?.email || mfaUser?.full_name}</strong>
                {mfaUser?.company_name && <span style={{ color: '#1e40af', fontWeight: '600' }}> ({mfaUser.company_name})</span>}.
              </p>
              <div style={{ fontSize: '0.74rem', background: '#ecfdf5', color: '#065f46', border: '1px solid #a7f3d0', borderRadius: '6px', padding: '6px 10px', display: 'flex', alignItems: 'center', gap: '6px' }}>
                <span>🛡️ RFC 6238 TOTP Standard &bull; Google / MS Authenticator</span>
              </div>
            </div>

            <div style={{ marginBottom: '18px' }}>
              <label style={labelStyle}>Enter 6-Digit Authenticator Code or Backup Key</label>
              <div style={{ position: 'relative' }}>
                <KeyRound size={16} style={{ position: 'absolute', left: '12px', top: '50%', transform: 'translateY(-50%)', color: '#9ca3af' }} />
                <input
                  type="text"
                  style={{ ...inputStyle, letterSpacing: '3px', fontSize: '1.1rem', fontWeight: '700', textAlign: 'center', paddingLeft: '36px' }}
                  placeholder="000000 or BACKUP-CODE"
                  value={totpCode}
                  onChange={e => setTotpCode(e.target.value.toUpperCase())}
                  required
                  autoFocus
                />
              </div>
              <div style={{ marginTop: '8px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '4px' }}>
                <span style={{ fontSize: '0.72rem', color: '#64748b' }}>Emergency Demo Key:</span>
                {mfaUser?.email?.includes('sbi') && (
                  <button type="button" onClick={() => setTotpCode('SBI-SEC-01')} style={{ fontSize: '0.72rem', color: '#2563eb', background: '#eff6ff', border: '1px solid #bfdbfe', borderRadius: '12px', padding: '2px 8px', cursor: 'pointer', fontWeight: '600' }}>
                    Auto-fill SBI-SEC-01
                  </button>
                )}
                {mfaUser?.email?.includes('rbi') && (
                  <button type="button" onClick={() => setTotpCode('RBI-SEC-01')} style={{ fontSize: '0.72rem', color: '#b45309', background: '#fef3c7', border: '1px solid #fde68a', borderRadius: '12px', padding: '2px 8px', cursor: 'pointer', fontWeight: '600' }}>
                    Auto-fill RBI-SEC-01
                  </button>
                )}
                {mfaUser?.email?.includes('hdfc') && (
                  <button type="button" onClick={() => setTotpCode('HDF-SEC-01')} style={{ fontSize: '0.72rem', color: '#0369a1', background: '#f0f9ff', border: '1px solid #bae6fd', borderRadius: '12px', padding: '2px 8px', cursor: 'pointer', fontWeight: '600' }}>
                    Auto-fill HDF-SEC-01
                  </button>
                )}
              </div>
            </div>

            <button type="submit" style={btnPrimary} disabled={loading}>
              {loading ? 'Verifying 2FA...' : <><ShieldCheck size={16} /> Complete Secure Login</>}
            </button>

            <button
              type="button"
              onClick={() => { setMfaStep(false); setPreAuthToken(''); setTotpCode(''); setErrorMsg(null); }}
              style={{ width: '100%', marginTop: '10px', padding: '9px', background: 'transparent', border: '1px solid #cbd5e1', borderRadius: '8px', color: '#64748b', fontSize: '0.82rem', fontWeight: '600', cursor: 'pointer' }}
            >
              Cancel & Return
            </button>
          </form>
        ) : (
          <>
            {/* Role Toggle */}
            <div style={{ display: 'flex', background: '#f1f5f9', borderRadius: '10px', padding: '4px', marginBottom: '22px' }}>
              {[
                { id: 'customer', label: t('login_cust_tab') },
                { id: 'admin', label: t('login_staff_tab') },
              ].map(tab => (
                <button
                  key={tab.id}
                  type="button"
                  onClick={() => handleRoleChange(tab.id)}
                  style={{
                    flex: 1, padding: '9px 6px', border: 'none', borderRadius: '7px', cursor: 'pointer',
                    background: loginRole === tab.id ? 'white' : 'transparent',
                    fontWeight: loginRole === tab.id ? '700' : '500',
                    color: loginRole === tab.id ? '#1e40af' : '#6b7280',
                    fontSize: '0.83rem',
                    boxShadow: loginRole === tab.id ? '0 1px 4px rgba(0,0,0,0.12)' : 'none',
                    transition: 'all 0.2s',
                  }}
                >
                  {tab.label}
                </button>
              ))}
            </div>

            {/* Quick-fill demo buttons */}
            <div style={{ display: 'flex', gap: '6px', marginBottom: '14px', flexWrap: 'wrap' }}>
              {loginRole === 'customer' ? (
                <button type="button" onClick={() => { setEmail('user@test.com'); setPassword('user123'); setCustomerMode('signin'); setErrorMsg(null); }}
                  style={{ fontSize: '0.72rem', padding: '4px 10px', border: '1px solid #bfdbfe', borderRadius: '20px', background: '#eff6ff', color: '#1d4ed8', cursor: 'pointer', fontWeight: '600' }}>
                  🧪 Demo Customer
                </button>
              ) : (
                <>
                  <button type="button" onClick={() => { setEmail('rbi_admin'); setPassword('Admin@rbi2026'); setErrorMsg(null); }}
                    style={{ fontSize: '0.72rem', padding: '4px 8px', border: '1px solid #fde68a', borderRadius: '20px', background: '#fef3c7', color: '#92400e', cursor: 'pointer', fontWeight: '700' }}>
                    ⚖️ RBI Admin
                  </button>
                  <button type="button" onClick={() => { setEmail('admin_sbi'); setPassword('Admin@sbi2026'); setErrorMsg(null); }}
                    style={{ fontSize: '0.72rem', padding: '4px 8px', border: '1px solid #bfdbfe', borderRadius: '20px', background: '#eff6ff', color: '#1d4ed8', cursor: 'pointer', fontWeight: '700' }}>
                    🏛️ SBI Admin
                  </button>
                  <button type="button" onClick={() => { setEmail('admin_hdfc'); setPassword('Admin@hdfc2026'); setErrorMsg(null); }}
                    style={{ fontSize: '0.72rem', padding: '4px 8px', border: '1px solid #bae6fd', borderRadius: '20px', background: '#f0f9ff', color: '#0369a1', cursor: 'pointer', fontWeight: '700' }}>
                    🏦 HDFC Admin
                  </button>
                  <button type="button" onClick={() => { setEmail('officer_retail'); setPassword('emp123'); setErrorMsg(null); }}
                    style={{ fontSize: '0.72rem', padding: '4px 8px', border: '1px solid #d1fae5', borderRadius: '20px', background: '#ecfdf5', color: '#065f46', cursor: 'pointer', fontWeight: '600' }}>
                    👮 Officer
                  </button>
                </>
              )}
            </div>

            {/* Customer mode tabs */}
            {loginRole === 'customer' && (
              <div style={{ display: 'flex', borderBottom: '1px solid #e5e7eb', marginBottom: '20px' }}>
                <button style={tabBtnStyle(customerMode === 'signin')} onClick={() => { setCustomerMode('signin'); setErrorMsg(null); }}>
                  {t('login_tab_signin')}
                </button>
                <button style={tabBtnStyle(customerMode === 'signup')} onClick={() => { setCustomerMode('signup'); setErrorMsg(null); }}>
                  {t('login_tab_signup')}
                </button>
              </div>
            )}

        {/* ── ADMIN FORM ── */}
        {loginRole === 'admin' && (
          <form onSubmit={handleSignIn}>
            <div style={{ marginBottom: '16px' }}>
              <label style={labelStyle}>{t('login_official_email')}</label>
              <div style={{ position: 'relative' }}>
                <Mail size={15} style={{ position: 'absolute', left: '12px', top: '50%', transform: 'translateY(-50%)', color: '#9ca3af' }} />
                <input
                  type="text"
                  style={inputStyle}
                  placeholder="username or email"
                  value={email}
                  onChange={e => setEmail(e.target.value)}
                  required
                  autoComplete="username"
                />
              </div>
            </div>

            <div style={{ marginBottom: '20px' }}>
              <label style={labelStyle}>{t('login_password_label')}</label>
              <div style={{ position: 'relative' }}>
                <Lock size={15} style={{ position: 'absolute', left: '12px', top: '50%', transform: 'translateY(-50%)', color: '#9ca3af' }} />
                <input
                  type={showPass ? 'text' : 'password'}
                  style={{ ...inputStyle, paddingRight: '40px' }}
                  placeholder="••••••••"
                  value={password}
                  onChange={e => setPassword(e.target.value)}
                  required
                  autoComplete="current-password"
                />
                <button type="button" onClick={() => setShowPass(p => !p)}
                  style={{ position: 'absolute', right: '12px', top: '50%', transform: 'translateY(-50%)', background: 'none', border: 'none', cursor: 'pointer', color: '#9ca3af', padding: 0 }}>
                  {showPass ? <EyeOff size={15} /> : <Eye size={15} />}
                </button>
              </div>
            </div>

            <button type="submit" style={btnPrimary} disabled={loading}>
              {loading ? t('login_verifying') : <><LogIn size={16} /> {t('login_btn_staff_signin')}</>}
            </button>

            <div style={{ marginTop: '18px', padding: '12px 14px', background: '#f8fafc', borderRadius: '8px', border: '1px solid #e5e7eb' }}>
              <div style={{ fontSize: '0.75rem', color: '#6b7280', display: 'flex', alignItems: 'center', gap: '6px' }}>
                <Shield size={12} color="#6b7280" />
                <span>{t('login_staff_disclaimer')}</span>
              </div>
            </div>
          </form>
        )}

        {/* ── CUSTOMER SIGN IN ── */}
        {loginRole === 'customer' && customerMode === 'signin' && (
          <form onSubmit={handleSignIn}>
            <div style={{ marginBottom: '16px' }}>
              <label style={labelStyle}>{t('login_email_label')}</label>
              <div style={{ position: 'relative' }}>
                <Mail size={15} style={{ position: 'absolute', left: '12px', top: '50%', transform: 'translateY(-50%)', color: '#9ca3af' }} />
                <input
                  type="email"
                  style={inputStyle}
                  placeholder="you@gmail.com"
                  value={email}
                  onChange={e => setEmail(e.target.value)}
                  required
                  autoComplete="email"
                />
              </div>
            </div>

            <div style={{ marginBottom: '22px' }}>
              <label style={labelStyle}>{t('login_password_label')}</label>
              <div style={{ position: 'relative' }}>
                <Lock size={15} style={{ position: 'absolute', left: '12px', top: '50%', transform: 'translateY(-50%)', color: '#9ca3af' }} />
                <input
                  type={showPass ? 'text' : 'password'}
                  style={{ ...inputStyle, paddingRight: '40px' }}
                  placeholder="••••••••"
                  value={password}
                  onChange={e => setPassword(e.target.value)}
                  required
                  autoComplete="current-password"
                />
                <button type="button" onClick={() => setShowPass(p => !p)}
                  style={{ position: 'absolute', right: '12px', top: '50%', transform: 'translateY(-50%)', background: 'none', border: 'none', cursor: 'pointer', color: '#9ca3af', padding: 0 }}>
                  {showPass ? <EyeOff size={15} /> : <Eye size={15} />}
                </button>
              </div>
            </div>

            <button type="submit" style={btnPrimary} disabled={loading}>
              {loading ? t('login_signing_in') : <><LogIn size={16} /> {t('login_btn_signin')} <ChevronRight size={15} /></>}
            </button>

            <p style={{ textAlign: 'center', marginTop: '18px', fontSize: '0.875rem', color: '#6b7280' }}>
              {t('login_no_acc')}{' '}
              <button type="button" onClick={() => { setCustomerMode('signup'); setErrorMsg(null); }}
                style={{ background: 'none', border: 'none', color: '#1e40af', fontWeight: '700', cursor: 'pointer', fontSize: '0.875rem' }}>
                {t('login_register_here')}
              </button>
            </p>
          </form>
        )}

        {/* ── CUSTOMER SIGN UP ── */}
        {loginRole === 'customer' && customerMode === 'signup' && (
          <form onSubmit={handleSignUp}>
            <div style={{ marginBottom: '14px' }}>
              <label style={labelStyle}>{t('login_fullname_label')}</label>
              <div style={{ position: 'relative' }}>
                <UserPlus size={15} style={{ position: 'absolute', left: '12px', top: '50%', transform: 'translateY(-50%)', color: '#9ca3af' }} />
                <input
                  type="text"
                  style={inputStyle}
                  placeholder={lang === 'hi' ? 'उदा. राहुल शर्मा' : 'e.g. Rahul Sharma'}
                  value={fullName}
                  onChange={e => setFullName(e.target.value)}
                  autoComplete="name"
                />
              </div>
            </div>

            <div style={{ marginBottom: '14px' }}>
              <label style={labelStyle}>{t('login_email_label')}</label>
              <div style={{ position: 'relative' }}>
                <Mail size={15} style={{ position: 'absolute', left: '12px', top: '50%', transform: 'translateY(-50%)', color: '#9ca3af' }} />
                <input
                  type="email"
                  style={inputStyle}
                  placeholder="you@gmail.com"
                  value={email}
                  onChange={e => setEmail(e.target.value)}
                  required
                  autoComplete="email"
                />
              </div>
            </div>

            <div style={{ marginBottom: '14px' }}>
              <label style={labelStyle}>{t('login_password_label')}</label>
              <div style={{ position: 'relative' }}>
                <Lock size={15} style={{ position: 'absolute', left: '12px', top: '50%', transform: 'translateY(-50%)', color: '#9ca3af' }} />
                <input
                  type={showPass ? 'text' : 'password'}
                  style={{ ...inputStyle, paddingRight: '40px' }}
                  placeholder={lang === 'hi' ? 'कम से कम 6 अक्षर' : 'Minimum 6 characters'}
                  value={password}
                  onChange={e => setPassword(e.target.value)}
                  required
                  autoComplete="new-password"
                />
                <button type="button" onClick={() => setShowPass(p => !p)}
                  style={{ position: 'absolute', right: '12px', top: '50%', transform: 'translateY(-50%)', background: 'none', border: 'none', cursor: 'pointer', color: '#9ca3af', padding: 0 }}>
                  {showPass ? <EyeOff size={15} /> : <Eye size={15} />}
                </button>
              </div>
            </div>

            <div style={{ marginBottom: '20px' }}>
              <label style={labelStyle}>{t('login_confirm_password')}</label>
              <div style={{ position: 'relative' }}>
                <Lock size={15} style={{ position: 'absolute', left: '12px', top: '50%', transform: 'translateY(-50%)', color: '#9ca3af' }} />
                <input
                  type={showConfirmPass ? 'text' : 'password'}
                  style={{ ...inputStyle, paddingRight: '40px' }}
                  placeholder={lang === 'hi' ? 'पासवर्ड पुनः दर्ज करें' : 'Re-enter your password'}
                  value={confirmPassword}
                  onChange={e => setConfirmPassword(e.target.value)}
                  required
                  autoComplete="new-password"
                />
                <button type="button" onClick={() => setShowConfirmPass(p => !p)}
                  style={{ position: 'absolute', right: '12px', top: '50%', transform: 'translateY(-50%)', background: 'none', border: 'none', cursor: 'pointer', color: '#9ca3af', padding: 0 }}>
                  {showConfirmPass ? <EyeOff size={15} /> : <Eye size={15} />}
                </button>
              </div>
            </div>

            <button type="submit" style={{ ...btnPrimary, background: 'linear-gradient(135deg, #166534, #16a34a)' }} disabled={loading}>
              {loading ? t('login_creating') : <><UserPlus size={16} /> {t('login_btn_create')}</>}
            </button>

            <p style={{ textAlign: 'center', marginTop: '18px', fontSize: '0.875rem', color: '#6b7280' }}>
              {t('login_already_acc')}{' '}
              <button type="button" onClick={() => { setCustomerMode('signin'); setErrorMsg(null); }}
                style={{ background: 'none', border: 'none', color: '#1e40af', fontWeight: '700', cursor: 'pointer', fontSize: '0.875rem' }}>
                {t('login_signin_here')}
              </button>
            </p>
          </form>
        )}
          </>
        )}

        {/* Footer */}
        <div style={{ marginTop: '28px', paddingTop: '20px', borderTop: '1px solid #f1f5f9', textAlign: 'center', fontSize: '0.75rem', color: '#9ca3af' }}>
          GrievanceIQ © 2026 &bull; {lang === 'hi' ? 'सुरक्षित बैंकिंग शिकायत पोर्टल • संपूर्ण डेटा एन्क्रिप्टेड' : 'Secured Banking Complaint Portal • All data encrypted'}
        </div>
      </div>
    </div>
  );
}
