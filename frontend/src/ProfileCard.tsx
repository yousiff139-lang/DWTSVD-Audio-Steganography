import React, { useState } from 'react';
import styled from 'styled-components';
import { motion, AnimatePresence } from 'framer-motion';

interface ProfileCardProps {
  name: string;
  role: string;
  specialization: string;
  imageSrc: string;
  githubUrl: string;
  email: string;
}

const ProfileCard: React.FC<ProfileCardProps> = ({ name, role, specialization, imageSrc, githubUrl, email }) => {
  const [isHovered, setIsHovered] = useState(false);

  const handleCopyEmail = (e: React.MouseEvent) => {
    e.stopPropagation();
    navigator.clipboard.writeText(email);
    alert(`Copied ${email} to clipboard! You can contact us now.`);
  };

  const nameParts = name.split(' ');
  const firstName = nameParts[0];
  const lastName = nameParts.slice(1).join(' ');

  return (
    <CardContainer
      onMouseEnter={() => setIsHovered(true)}
      onMouseLeave={() => setIsHovered(false)}
      initial={{ scale: 1 }}
      whileHover={{ y: -8, boxShadow: "0 25px 50px -12px rgba(0, 0, 0, 0.6)" }}
      transition={{ duration: 0.4, ease: "easeOut" }}
    >
      {/* 
        This absolute avatar will cover the whole card initially, 
        and scale down to the top left when hovered 
      */}
      <motion.div
        className="avatar-wrapper"
        initial={false}
        animate={{
          width: isHovered ? "80px" : "100%",
          height: isHovered ? "80px" : "100%",
          top: isHovered ? "24px" : "0px",
          left: isHovered ? "24px" : "0px",
          borderRadius: isHovered ? "40px" : "28px",
          boxShadow: isHovered 
            ? "0px 0px 0px 3px #1e293b, 0px 0px 0px 5px #6366f1, 0px 10px 25px rgba(0,0,0,0.5)" 
            : "0px 0px 0px 0px #1e293b, 0px 0px 0px 0px #6366f1, 0px 0px 0px rgba(0,0,0,0)"
        }}
        transition={{ type: "spring", stiffness: 260, damping: 25 }}
      >
        <img src={imageSrc} alt={name} className="avatar-img" />
      </motion.div>

      {/* The content revealed on hover */}
      <div className="card-inner">
        <AnimatePresence>
          {isHovered && (
            <motion.div
              className="content-area"
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -20, transition: { duration: 0.2 } }}
              transition={{ duration: 0.4, delay: 0.1, ease: "easeOut" }}
            >
              <div className="text-content">
                <motion.h2 
                  className="name"
                  initial={{ opacity: 0, y: 10 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ delay: 0.15 }}
                >
                  {firstName} <span>{lastName}</span>
                </motion.h2>
                <motion.p 
                  className="role"
                  initial={{ opacity: 0, y: 10 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ delay: 0.2 }}
                >
                  {role}
                </motion.p>
                <motion.div 
                  className="divider" 
                  initial={{ opacity: 0, scaleX: 0 }}
                  animate={{ opacity: 1, scaleX: 1 }}
                  transition={{ delay: 0.25 }}
                />
                <motion.p 
                  className="specialization"
                  initial={{ opacity: 0, y: 10 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ delay: 0.3 }}
                >
                  {specialization}
                </motion.p>
              </div>

              <motion.div 
                className="bottom-nav"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.35, type: "spring", stiffness: 200 }}
              >
                <div style={{ display: 'flex', gap: '12px' }}>
                  <a 
                    href={githubUrl} 
                    target="_blank" 
                    rel="noopener noreferrer" 
                    className="social-icon" 
                    title="View GitHub"
                  >
                    <svg viewBox="0 0 24 24" width="20" height="20">
                      <path fill="currentColor" d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/>
                    </svg>
                  </a>
                </div>

                <motion.button 
                  className="contact-btn"
                  whileHover={{ scale: 1.05 }}
                  whileTap={{ scale: 0.95 }}
                  onClick={handleCopyEmail}
                >
                  Contact Me
                </motion.button>
              </motion.div>
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </CardContainer>
  );
};

const CardContainer = styled(motion.div)`
  width: 320px;
  height: 440px;
  position: relative;
  border-radius: 28px;
  background: #1e293b; /* Dark Slate Base */
  box-shadow: 15px 15px 40px rgba(0, 0, 0, 0.4), 
              -5px -5px 20px rgba(255, 255, 255, 0.03); /* Soft inner glow float */
  cursor: pointer;
  /* overflow: hidden removed so we can see the shadow on the avatar cleanly sometimes, 
     but keeping it ensures the big avatar corners match card corners */
  overflow: hidden; 
  /* Fallback border */
  border: 1px solid rgba(255,255,255,0.05);

  .card-inner {
    position: relative;
    width: 100%;
    height: 100%;
    padding: 24px;
    display: flex;
    flex-direction: column;
    /* This z-index is lower than the hero but when motion fires, content handles itself */
  }

  .avatar-wrapper {
    position: absolute;
    z-index: 10;
    overflow: hidden;
    background: #0f172a;
    /* No border radius here in css, handled entirely by framer motion */
  }

  .avatar-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center;
  }

  .content-area {
    position: absolute;
    top: 120px; /* Space given for the 80px avatar plus 24px top padding and some gap */
    left: 24px;
    right: 24px;
    bottom: 24px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    z-index: 5;
  }

  .text-content {
    display: flex;
    flex-direction: column;
  }

  .name {
    font-size: 28px;
    font-weight: 700;
    color: #f8fafc;
    margin: 0 0 8px 0;
    letter-spacing: -0.5px;
    span {
      font-weight: 300;
      color: #94a3b8;
    }
  }

  .role {
    font-size: 15px;
    font-weight: 500;
    color: #818cf8; /* Indigo accent */
    margin: 0;
    text-transform: uppercase;
    letter-spacing: 1px;
  }

  .divider {
    width: 48px;
    height: 3px;
    background: linear-gradient(90deg, #6366f1, #a855f7);
    margin: 20px 0;
    border-radius: 4px;
    transform-origin: left;
  }

  .specialization {
    font-size: 15px;
    color: #cbd5e1;
    line-height: 1.6;
    margin: 0;
  }

  .bottom-nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: auto;
    padding-top: 16px;
    border-top: 1px solid rgba(255, 255, 255, 0.05);
  }

  .social-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: #0f172a;
    color: #94a3b8;
    text-decoration: none;
    transition: all 0.3s ease;
    box-shadow: inset 1px 1px 2px rgba(255,255,255,0.05),
                2px 2px 8px rgba(0,0,0,0.4);

    &:hover {
      color: #ffffff;
      background: #6366f1;
      transform: translateY(-2px);
      box-shadow: 0 6px 15px rgba(99, 102, 241, 0.4);
    }
  }

  .contact-btn {
    padding: 12px 24px;
    background: linear-gradient(180deg, #818cf8 0%, #4f46e5 100%);
    border: none;
    border-radius: 999px;
    color: white;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    /* Soft UI simulated top down lighting using inset shadows */
    box-shadow: 0 4px 15px rgba(79, 70, 229, 0.3),
                inset 0 2px 1px rgba(255, 255, 255, 0.4),
                inset 0 -2px 1px rgba(0, 0, 0, 0.1);
    transition: box-shadow 0.2s ease;

    &:hover {
      box-shadow: 0 8px 25px rgba(79, 70, 229, 0.5),
                  inset 0 2px 1px rgba(255, 255, 255, 0.6),
                  inset 0 -2px 1px rgba(0, 0, 0, 0.1);
    }
    
    &:active {
      box-shadow: 0 2px 10px rgba(79, 70, 229, 0.4),
                  inset 0 2px 5px rgba(0, 0, 0, 0.2);
    }
  }
`;

export default ProfileCard;
