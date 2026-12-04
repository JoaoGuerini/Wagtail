export type CaptionLine = {
  words: string[];
  highlightWord?: string;
};

export const copy = {
  hook: {
    leftGroup: ['Vai', 'viajar.'],
    rightGroup: ['E o', 'Rex?'],
    highlightWord: 'Rex?',
  },
  roles: {
    headline: [{ words: ['Um', 'app,'] }, { words: ['dois', 'papéis.'], highlightWord: 'dois' }] as CaptionLine[],
    tutorNote: 'tem o pet',
    caregiverNote: 'cuida no bairro',
  },
  home: [{ words: ['Hospedagem,'] }, { words: ['passeio', 'ou', 'visita.'] }] as CaptionLine[],
  location: [{ words: ['Cuidadores', 'num'] }, { words: ['raio', 'de', '5 km.'], highlightWord: '5 km.' }] as CaptionLine[],
  caregivers: [{ words: ['Escolha', 'quem', 'tem'] }, { words: ['selo', 'e', 'nota.'], highlightWord: 'selo' }] as CaptionLine[],
  request: [{ words: ['Pedido', 'revisado,'] }, { words: ['enviado', 'no', 'chat.'] }] as CaptionLine[],
  caregiverOffer: [{ words: ['Define', 'preço,'] }, { words: ['agenda', 'e', 'espécies.'], highlightWord: 'preço,' }] as CaptionLine[],
  caregiverRequest: [{ words: ['Recebe', 'o', 'pedido'] }, { words: ['e', 'aceita.'], highlightWord: 'aceita.' }] as CaptionLine[],
  terms: [{ words: ['Termo', 'aceito'] }, { words: ['pelos', 'dois', 'lados.'] }] as CaptionLine[],
  bothSides: {
    caregiver: [{ words: ['Ele', 'cuida.'], highlightWord: 'cuida.' }] as CaptionLine[],
    tutor: [{ words: ['Você', 'acompanha.'], highlightWord: 'acompanha.' }] as CaptionLine[],
  },
  rating: [{ words: ['Tutor', 'e', 'cuidador'] }, { words: ['se', 'avaliam.'] }] as CaptionLine[],
  roleLabels: { tutor: 'Tutor', cuidador: 'Cuidador' },
  outro: {
    tagline: ['Cuidar', 'do', 'seu', 'pet', 'virou', 'coisa', 'de', 'vizinho.'],
    callToAction: 'Em breve.',
  },
} as const;
