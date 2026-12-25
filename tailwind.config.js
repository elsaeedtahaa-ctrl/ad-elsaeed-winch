/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./*.html",
    "./blog/*.html",
    "./videos/*.html",
    "./scripts/*.py",
    "./assets/js/*.js",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['"Cairo"', 'system-ui', '-apple-system', '"Segoe UI"', 'Tahoma', 'sans-serif'],
      },
      colors: {
        navy: {
          950: '#071121',
          900: '#0a1628',
          850: '#0d1d34',
          800: '#0f2340',
          700: '#163056',
        },
      },
    },
  },
  plugins: [],
}
