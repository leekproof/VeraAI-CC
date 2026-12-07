<script lang="ts">
	import { goto } from '$app/navigation';

	function navigateToPrompt() {
		goto('/prompt');
	}
</script>

<main class="min-h-screen bg-white dark:bg-black text-slate-950 dark:text-white font-mono">
	<!-- Hero Section -->
	<div class="min-h-screen border-b-4 border-slate-950 dark:border-white flex flex-col justify-center items-center px-4 py-12">
		<div class="w-full max-w-4xl">
			<!-- Title -->
			<h1 class="text-8xl md:text-9xl font-black mb-8 text-center leading-none tracking-tighter">
				VERA AI
			</h1>

			<!-- Divider -->
			<div class="h-1 bg-slate-950 dark:bg-white mb-8"></div>

			<!-- Description -->
			<div class="grid grid-cols-1 md:grid-cols-2 gap-8 mb-12 text-lg">
				<div class="border-4 border-slate-950 dark:border-white p-6">
					<p class="font-bold mb-2">CONCEPT</p>
					<p class="text-sm leading-relaxed">
						Transform raw input—topics, links, PDFs—into comprehensive documents. Powered by LLAMA 3.2 4B.
						No frills. No gradients. Pure functionality.
					</p>
				</div>

				<div class="border-4 border-slate-950 dark:border-white p-6">
					<p class="font-bold mb-2">CAPABILITIES</p>
					<p class="text-sm leading-relaxed">
						Web scraping. PDF processing. Multi-format export. Markdown, PDF, DOCX, TXT, HTML.
						All in one system.
					</p>
				</div>
			</div>

			<!-- CTA Button -->
			<div class="flex justify-center mb-12">
				<button
					onclick={navigateToPrompt}
					class="border-4 border-slate-950 dark:border-white bg-slate-950 dark:bg-white text-white dark:text-black px-12 py-4 text-xl font-bold hover:bg-white hover:dark:bg-black hover:text-slate-950 hover:dark:text-white transition-all transform active:translate-y-1"
				>
					START ─────────────────────
				</button>
			</div>

			<!-- Features Grid -->
			<div class="grid grid-cols-1 md:grid-cols-3 gap-8">
				<!-- Feature 1 -->
				<div class="border-4 border-slate-950 dark:border-white p-8 bg-slate-100 dark:bg-slate-900">
					<p class="text-4xl font-black mb-4">01</p>
					<p class="font-bold text-lg mb-2">WEB SCRAPING</p>
					<p class="text-sm">Automatically extract content from URLs</p>
				</div>

				<!-- Feature 2 -->
				<div class="border-4 border-slate-950 dark:border-white p-8 bg-slate-100 dark:bg-slate-900">
					<p class="text-4xl font-black mb-4">02</p>
					<p class="font-bold text-lg mb-2">PDF PROCESSING</p>
					<p class="text-sm">Upload and process multiple PDF files</p>
				</div>

				<!-- Feature 3 -->
				<div class="border-4 border-slate-950 dark:border-white p-8 bg-slate-100 dark:bg-slate-900">
					<p class="text-4xl font-black mb-4">03</p>
					<p class="font-bold text-lg mb-2">MULTI-FORMAT</p>
					<p class="text-sm">Export to 5 different document formats</p>
				</div>
			</div>
		</div>
	</div>

	<!-- Footer -->
	<footer class="border-t-4 border-slate-950 dark:border-white py-8 px-4">
		<div class="max-w-4xl mx-auto">
			<p class="text-sm">
				MADE BY
				<a href="https://maniksharma.xyz" class="underline hover:no-underline font-bold">MANIK SHARMA</a>
			</p>
		</div>
	</footer>
</main>

