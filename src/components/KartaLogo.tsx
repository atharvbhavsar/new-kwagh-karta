// Premium KARTA AI Logo — Fintech Hexagon Neural Mark
export default function KartaLogo({ size = 36 }: { size?: number }) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 100 100"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
    >
      <defs>
        <linearGradient id="hex-bg" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#0F2057" />
          <stop offset="60%" stopColor="#1B48C4" />
          <stop offset="100%" stopColor="#3B82F6" />
        </linearGradient>
        <linearGradient id="hex-glow" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stopColor="#FFFFFF" stopOpacity="0.18" />
          <stop offset="100%" stopColor="#FFFFFF" stopOpacity="0" />
        </linearGradient>
        <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
          <feDropShadow dx="0" dy="2" stdDeviation="3" floodColor="#1B48C4" floodOpacity="0.4" />
        </filter>
      </defs>

      {/* Hexagon base */}
      <polygon
        points="50,5 93,27.5 93,72.5 50,95 7,72.5 7,27.5"
        fill="url(#hex-bg)"
        filter="url(#shadow)"
      />

      {/* Gloss overlay top-half */}
      <polygon
        points="50,5 93,27.5 93,52 50,52 7,52 7,27.5"
        fill="url(#hex-glow)"
      />

      {/* Subtle border */}
      <polygon
        points="50,5 93,27.5 93,72.5 50,95 7,72.5 7,27.5"
        stroke="#FFFFFF"
        strokeOpacity="0.15"
        strokeWidth="1.5"
        fill="none"
      />

      {/* Bold K letterform */}
      <line x1="33" y1="28" x2="33" y2="72" stroke="white" strokeWidth="10" strokeLinecap="round"/>
      <line x1="33" y1="50" x2="62" y2="28" stroke="white" strokeWidth="9" strokeLinecap="round" strokeLinejoin="round"/>
      <line x1="33" y1="50" x2="64" y2="72" stroke="white" strokeWidth="9" strokeLinecap="round" strokeLinejoin="round"/>

      {/* AI accent dot — electric blue */}
      <circle cx="68" cy="28" r="6" fill="#60A5FA" />
      <circle cx="68" cy="28" r="3" fill="white" opacity="0.9" />
    </svg>
  );
}
