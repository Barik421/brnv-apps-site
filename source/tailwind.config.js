/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [__dirname + '/../*.html', __dirname + '/../uk/*.html', __dirname + '/site.js'],
  theme: {
    extend: {
      colors: {
        bg: '#0E0C17',
        surface: '#1A1728',
        'surface-high': '#221E35',
        'surface-top': '#29243F',
        line: '#2E2A48',
        ink: '#F2F0FF',
        muted: '#A9A3E8',
        accent: '#7F77DD',
        'accent-soft': '#282344',
        teal: '#2DD4BF',
      },
      borderRadius: { sm: '6px', DEFAULT: '10px', md: '12px', lg: '16px', xl: '24px' },
      fontFamily: {
        head: ['Manrope', 'system-ui', 'sans-serif'],
        body: ['Inter', 'system-ui', 'sans-serif'],
      },
      fontSize: {
        'display-lg': ['64px', { lineHeight: '70px', letterSpacing: '-1.5px', fontWeight: '800' }],
        'display-sm': ['38px', { lineHeight: '44px', letterSpacing: '-0.75px', fontWeight: '800' }],
        'display-md': ['44px', { lineHeight: '50px', letterSpacing: '-1px', fontWeight: '800' }],
        'display-md-mobile': ['30px', { lineHeight: '36px', letterSpacing: '-0.5px', fontWeight: '800' }],
        'headline-lg': ['36px', { lineHeight: '42px', letterSpacing: '-0.75px', fontWeight: '800' }],
        'headline-md': ['24px', { lineHeight: '32px', letterSpacing: '-0.25px', fontWeight: '700' }],
        'title-lg': ['20px', { lineHeight: '28px', letterSpacing: '-0.15px', fontWeight: '700' }],
        'title-md': ['16px', { lineHeight: '24px', fontWeight: '700' }],
        'body-lg': ['18px', { lineHeight: '28px' }],
        'body-md': ['15px', { lineHeight: '24px' }],
        'label-lg': ['14px', { lineHeight: '20px', letterSpacing: '0.1px', fontWeight: '600' }],
        'label-md': ['13px', { lineHeight: '18px', letterSpacing: '0.1px', fontWeight: '500' }],
        'label-sm': ['12px', { lineHeight: '16px', letterSpacing: '0.4px', fontWeight: '500' }],
      },
    },
  },
  plugins: [],
};
