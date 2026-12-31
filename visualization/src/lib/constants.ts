import type { LearnState } from '../types';

// Storage keys
// !IMPORTANT: Do not change values, as they are used for persistent storage in the browser.
export const LEARNED_STORAGE_KEY = 'definit-db.learned';
export const FILTERS_STORAGE_KEY = 'definit-db.ui.filters';
export const PANEL_COLLAPSED_KEY = 'definit-db.ui.bottomPanelCollapsed';
export const OPEN_FIELDS_KEY = 'definit-db.ui.openFields';

// Learning-state colors
export const COLOR_NOT_READY = 'rgba(148, 163, 184, 0.18)';
export const COLOR_PRE_READY = 'rgba(148, 163, 184, 0.8)';
export const COLOR_READY = '#fbbf24';
export const COLOR_LEARNED = '#22c55e';

// Progress bar on the "Progress" button: the learning-state colors in dark
// variants (same hues), so the button label stays readable on top of the bar.
export const PROGRESS_BAR_COLORS: Record<LearnState, string> = {
  learned: '#166534', // dark green
  ready: '#7a5c02', // dark yellow
  'pre-ready': '#334155', // dark grey
  'not-ready': '#000000', // black
};

export const INFO_TEXT =
  'Welcome to DefinIT learning platform!\n\n' +
  'The platform helps you to learn or review key definitions related to computer science and mathematics. ' +
  'Definitions are organized topologically to create a smooth and logical learning experience.\n\n' +
  'Preparing for coding interviews? Start with "Data Structures and Algorithms".\n\n' +
  'Curious about the AI tools becoming part of everyday life? "LLM-based systems" introduces the concepts behind the large language models that power them.\n\n' +
  'Give it a try, take it easy, and have fun! Feedback is always appreciated. Feel free to contact me at janbielecki94@gmail.com.';
