# Ghid de Compatibilitate - UNIVERSAL AI COMMANDS v1.3.0

O regulă fundamentală a acestui catalog este **să nu amestecăm niciodată comenzile descriptive create de noi cu sintaxa nativă reală a platformelor AI**.

## Cele 5 Clase de Compatibilitate

| Clasă | Număr comenzi | Semnificație |
|-------|---------------|--------------|
| `UNIVERSAL PROMPT` | 829 | Expresie descriptivă universală utilizabilă în prompturi generale (se extinde în limbaj natural). |
| `CUSTOM ALIAS` | 105 | Modificator sau control universal definit de catalog (Domeniile 28–29). |
| `WORKFLOW ACTION` | 24 | Acțiune de automatizare, tool-calling sau agent AI (Domeniul 15). |
| `PLATFORM COMMAND` | 43 | Comandă slash, mențiune sau meta-etichetă **reală, verificată** (Domeniul 30). |
| `MODEL PARAMETER` | 33 | Parametru tehnic **real, verificat** recunoscut de model/API (Domeniul 30). |

## Platforme AI Verificate (Domeniul 30)

| Platformă | Categorie | Sintaxă nativă verificată |
|-----------|-----------|---------------------------|
| **Midjourney** | Image Generation | `/imagine, --ar, --v, --stylize, --chaos, --no, --seed, --cref, --sref, --tile, --raw` |
| **Stable Diffusion** | Image Generation | `(token:1.3), negative_prompt, cfg_scale, steps, sampler, <lora:name:0.8>` |
| **Flux** | Image Generation | `Natural language descriptive prompting + guidance/steps parameters` |
| **DALL-E 3** | Image Generation | `Natural language descriptive prompts (integrated in ChatGPT)` |
| **ChatGPT** | LLM / Multimodal | `/search, /canvas, /reason, @gpt, API: temperature, top_p, max_tokens, response_format` |
| **Claude** | LLM / Coding | `Claude Code: /help, /clear, /compact, /init, /review, /model; Prompting: <xml_tags>, extended_thinking` |
| **Gemini** | LLM / Multimodal | `Natural language multimodal prompts, Workspace extensions (@Google Drive, @Docs)` |
| **Cursor** | AI Coding IDE | `@codebase, @files, @docs, @web, @git` |
| **GitHub Copilot** | AI Coding IDE | `/fix, /tests, /doc, /new, #file, @workspace` |
| **Suno** | AI Audio & Music | `[Verse], [Chorus], [Bridge], [Drop], [Instrumental], [Outro]` |
| **Udio** | AI Audio & Music | `[Verse], [Chorus], [Bridge], [Instrumental], [Outro]` |
| **Runway** | AI Video | `motion_brush, camera_control, first_frame_lock, extend_video` |
| **Sora** | AI Video | `Descriptive cinematic prompts, storyboard timeline, aspect ratio & duration presets` |
| **Kling** | AI Video | `camera_control, motion_brush, start/end keyframe interpolation` |
| **Perplexity** | AI Search & Research | `focus:academic, focus:writing, site:domain.com, filetype:pdf` |
| **ElevenLabs** | AI Voice & Audio | `stability, similarity_boost, style, speaker_boost` |
