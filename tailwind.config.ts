import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        'swiggy-orange': '#FC8019',
        'swiggy-charcoal': '#282C3F',
        'swiggy-muted': '#686B78',
        'swiggy-border': '#E9E9EB',
        'swiggy-yellow': '#F3C334',
        'swiggy-green': '#60b246',
      },
      boxShadow: {
        'card': '0 2px 14px rgba(40, 44, 63, 0.08)',
      },
      borderRadius: {
        'lg': '8px',
      }
    },
  },
  plugins: [],
};
export default config;
