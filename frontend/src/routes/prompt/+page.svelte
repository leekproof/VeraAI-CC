<script lang="ts">
  let topic = ""
  let fileType = "md"
  let sources = ""
  let status = ""
  let working = false
  let uploadedFiles: File[] = []

  function handleFile(e: Event) {
    const file = (e.target as HTMLInputElement).files?.[0]
    if (file) uploadedFiles = [...uploadedFiles, file]
  }

  async function generate() {
    if (!topic) return
    working = true
    const messages = [
      "scraping sources...",
      "putting on the finishing touches...",
      "reading content...",
      "just a moment more...",
      "generating document...",
      "almost there...",
      "finalizing the masterpiece...",
      "we're on it...",
      "cooking up your document...",
      "assembling the pieces...",
      "star us on github",
      "ollama ftw"
    ]
    let i = 0
    status = messages[0]
    const interval = setInterval(() => {
      i = (i + 1) % messages.length
      status = messages[i]
    }, 5000)

    const urlList = sources.split(" ").filter(s => s.trim() !== "")

    // use FormData so we can send both json data and files
    const formData = new FormData()
    formData.append("topic", topic)
    formData.append("file_type", fileType)
    formData.append("sources", JSON.stringify(urlList))
    uploadedFiles.forEach(f => formData.append("pdfs", f))

    const response = await fetch("http://localhost:8000/generate", {
      method: "POST",
      body: formData
    })

    clearInterval(interval)
    status = "downloading..."

    const blob = await response.blob()
    const url = URL.createObjectURL(blob)
    const a = document.createElement("a")
    a.href = url
    a.download = topic.replace(/ /g, "_") + "." + fileType
    a.click()

    status = "done!"
    working = false
  }
</script>

<main class="min-h-screen bg-white dark:bg-black py-8 px-4 font-mono">
  <div class="max-w-4xl mx-auto">
    <!-- Header -->
    <div class="border-b-4 border-slate-950 dark:border-white pb-8 mb-8">
      <h1 class="text-5xl font-black text-slate-950 dark:text-white mb-2">CREATE DOCUMENT</h1>
      <p class="text-sm text-slate-600 dark:text-slate-400">LLAMA 3.2 4B POWERED</p>
    </div>

    <!-- Main Form Container -->
    <div class="border-4 border-slate-950 dark:border-white p-8 bg-white dark:bg-black">
      <!-- Topic Input -->
      <div class="mb-8">
        <label for="topic" class="block font-bold text-sm mb-3 uppercase">Topic / Prompt</label>
        <textarea
          id="topic"
          bind:value={topic}
          placeholder="Enter topic and any modifications..."
          class="w-full h-32 p-4 border-2 border-slate-950 dark:border-white bg-white dark:bg-black text-slate-950 dark:text-white font-mono text-sm resize-none focus:outline-none focus:border-4"
        ></textarea>
      </div>

      <!-- Grid: Output Format and Sources -->
      <div class="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
        <!-- Output Format -->
        <div>
          <label for="fileType" class="block font-bold text-sm mb-3 uppercase">Output Format</label>
          <select
            id="fileType"
            bind:value={fileType}
            class="w-full p-3 border-2 border-slate-950 dark:border-white bg-white dark:bg-black text-slate-950 dark:text-white font-mono text-sm cursor-pointer focus:outline-none focus:border-4"
          >
            <option value="md">MARKDOWN (.md)</option>
            <option value="pdf">PDF</option>
            <option value="docx">WORD (.docx)</option>
            <option value="txt">TEXT (.txt)</option>
            <option value="html">HTML</option>
          </select>
        </div>

        <!-- Extra Sources -->
        <div>
          <label for="sources" class="block font-bold text-sm mb-3 uppercase">Source URLs</label>
          <input
            id="sources"
            bind:value={sources}
            placeholder="space-separated urls"
            class="w-full p-3 border-2 border-slate-950 dark:border-white bg-white dark:bg-black text-slate-950 dark:text-white font-mono text-sm focus:outline-none focus:border-4"
          />
        </div>
      </div>

      <!-- File Upload Section -->
      <div class="mb-8 border-2 border-slate-950 dark:border-white p-6 bg-slate-100 dark:bg-slate-900">
        <p class="font-bold text-sm mb-4 uppercase">PDF Files</p>

        <!-- Uploaded Files List -->
        <div class="mb-4 space-y-2">
          {#each uploadedFiles as file}
            <div class="bg-white dark:bg-black border border-slate-950 dark:border-white p-2 text-sm">
              ► {file.name}
            </div>
          {/each}
        </div>

        <!-- File Input -->
        <input
          type="file"
          accept=".pdf"
          onchange={handleFile}
          class="hidden"
          id="fileInput"
        />
        <label for="fileInput" class="inline-block border-2 border-slate-950 dark:border-white px-6 py-2 bg-slate-200 dark:bg-slate-800 text-slate-950 dark:text-white font-bold text-sm cursor-pointer hover:bg-slate-950 hover:dark:bg-white hover:text-white hover:dark:text-black transition-colors uppercase">
          + ADD PDF
        </label>
      </div>

      <!-- Generate Button -->
      <button
        onclick={generate}
        disabled={working || !topic}
        class="w-full border-4 border-slate-950 dark:border-white bg-slate-950 dark:bg-white text-white dark:text-black px-6 py-4 font-bold text-lg uppercase hover:bg-white hover:dark:bg-black hover:text-slate-950 hover:dark:text-white transition-all disabled:opacity-50 disabled:cursor-not-allowed transform active:translate-y-1"
      >
        {working ? "GENERATING..." : "GENERATE DOCUMENT"}
      </button>

      <!-- Status Display -->
      {#if status && working}
        <div class="mt-6 border-2 border-slate-950 dark:border-white p-4 bg-slate-100 dark:bg-slate-900">
          <p class="font-mono text-sm text-center text-slate-950 dark:text-white">
            [{status}]
          </p>
        </div>
      {/if}
    </div>

    <!-- Footer -->
    <div class="border-t-4 border-slate-950 dark:border-white mt-12 pt-6">
      <p class="text-xs text-slate-600 dark:text-slate-400">
        MADE BY <a href="https://maniksharma.xyz" class="underline font-bold">MANIK SHARMA</a>
      </p>
    </div>
  </div>
</main>