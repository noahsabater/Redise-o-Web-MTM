// Datos globales de la marca (contenido literal de la web actual).

export const site = {
  name: 'MTM · Materiales Modernos',
  shortName: 'MTM',
  legalName: 'MTM – Materiales Modernos S.A.',
  tagline:
    'Redefiniendo la arquitectura moderna a través de la belleza atemporal de la tierra y la cerámica.',
  description:
    'Materiales premium para reformas y decoración de alto standing: revestimientos naturales, cal, microcementos, Tixol Nature y soluciones para humedades e interiores.',
  url: 'https://materialesmodernos.com',
  founded: 1994,
  // Datos fiscales (LSSI / Aviso legal)
  cif: 'A30234801',
  // Google Analytics 4 — pega el ID de medición (G-XXXXXXXXXX). Vacío = sin analítica.
  gaId: 'G-RMVKZHBWQM',
  contact: {
    address: 'P.I. Torre Alcayna · C/ San Pancracio 2 y 4, 30110 Churra, Murcia',
    email: 'mtm@mtm-murcia.com',
    phone: '+34 968 306 060',
    phoneTech: '+34 611 819 441',
    emailTech: 'tecnico@mtm-murcia.com',
  },
  // Horario de la tienda (el mismo que en Google Maps; dicho por Noah el 09-12-2026)
  hours: {
    text: 'Lunes a viernes, de 8:00 a 15:00',
    days: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
    opens: '08:00',
    closes: '15:00',
  },
  social: {
    instagram: 'https://www.instagram.com/mtm.materialesmodernos/',
    facebook: 'https://www.facebook.com/MTMmaterialesmodernos',
    linkedin: 'https://linkedin.com/company/mtmmaterialesmodernos',
    youtube: 'https://www.youtube.com/@mtmmaterialesmodernos',
  },
};

export type Site = typeof site;
