<script lang="ts">
	import './layout.css';
	import favicon from '$lib/assets/favicon.svg';
	import { darkMode } from '$lib/stores';

	let { children } = $props();

	function toggleDarkMode() {
		darkMode.toggle();
		if ($darkMode) {
			document.documentElement.classList.add('dark');
		} else {
			document.documentElement.classList.remove('dark');
		}
	}
</script>

<svelte:head><link rel="icon" href={favicon} /></svelte:head>

<div class="min-h-screen bg-white dark:bg-black text-slate-950 dark:text-white font-mono">
	<header class="border-b-2 border-slate-950 dark:border-white bg-white dark:bg-black sticky top-0 z-50">
		<nav class="max-w-full px-4 py-4 flex justify-between items-center">
			<div class="font-black text-xl tracking-tighter">VERA AI</div>
			<button
				onclick={toggleDarkMode}
				class="border-2 border-slate-950 dark:border-white p-2 hover:bg-slate-950 hover:dark:bg-white hover:text-white hover:dark:text-black transition-colors"
				aria-label="Toggle dark mode"
			>
				{#if $darkMode}
					<svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
						<path d="M17.293 13.293A8 8 0 016.707 2.707a8.001 8.001 0 1010.586 10.586z"></path>
					</svg>
				{:else}
					<svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
						<path
							fill-rule="evenodd"
							d="M10 2a1 1 0 011 1v2a1 1 0 11-2 0V3a1 1 0 011-1zm4 8a4 4 0 11-8 0 4 4 0 018 0zm-.464 4.95l-2.12-2.12a4 4 0 00-5.656 0l-.707.707a1 1 0 001.414 1.414l.707-.707a2 2 0 012.828 0l2.12 2.12a1 1 0 001.414-1.414zM2.05 13.536A1 1 0 103.464 12.12l-.707-.707a1 1 0 00-1.414 1.414l.707.707zm12.12 0l.707.707a1 1 0 001.414-1.414l-.707-.707a1 1 0 00-1.414 1.414z"
							clip-rule="evenodd"
						></path>
					</svg>
				{/if}
			</button>
		</nav>
	</header>

	<main>{@render children()}</main>
</div>


