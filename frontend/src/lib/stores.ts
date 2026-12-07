import { writable } from 'svelte/store';

// Initialize dark mode from localStorage or system preference
function createDarkModeStore() {
	const storedValue = typeof window !== 'undefined' ? localStorage.getItem('darkMode') : null;
	const initialDark = storedValue ? JSON.parse(storedValue) : false;

	const { subscribe, set } = writable<boolean>(initialDark);

	return {
		subscribe,
		toggle() {
			set((current) => {
				const newValue = !current;
				if (typeof window !== 'undefined') {
					localStorage.setItem('darkMode', JSON.stringify(newValue));
				}
				return newValue;
			});
		},
		set(value: boolean) {
			if (typeof window !== 'undefined') {
				localStorage.setItem('darkMode', JSON.stringify(value));
			}
			set(value);
		}
	};
}

export const darkMode = createDarkModeStore();
