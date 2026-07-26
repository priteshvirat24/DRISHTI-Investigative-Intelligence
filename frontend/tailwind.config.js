/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        background: "#081522",
        surface: "#10243A",
        surfaceElevated: "#16314B",
        border: "#2A2E39",
        accent: "#33D17A",
        accentHover: "#57F49D",
        textPrimary: "#F8FBFF",
        textSecondary: "#BFD1DE",
        warning: "#FFC857",
        error: "#FF5C70",
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
        mono: ['JetBrains Mono', 'monospace'],
      },
    },
  },
  plugins: [],
};
