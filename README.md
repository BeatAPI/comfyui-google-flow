# Google Flow API Alternative powered by Veo 3.1

[Explore the Veo 3.1 API](https://beatapi.io/veo-3.1-api) · [Veo 3.1 prompt gallery](https://github.com/BeatAPI/awesome-veo-3-1-prompts) · [Google Flow API guide](https://beatapi.io/blog/google-flow-api) · [Request fields](https://beatapi.io/docs/api-reference/video-api/veo-3-1)

Generate Veo 3.1 videos from ComfyUI. One BeatAPI key covers the workflow. Google Flow has no public API. This independent integration uses BeatAPI REST endpoints without Google subscription cookies, browser automation or a Google Cloud billing account.

[Read the Veo 3.1 pricing guide on GitBook](https://wmhub.gitbook.io/beatapi/model-guides/google-flow-api-veo-3-1-alternative-guide) · [Preview episode 13 on Spotify](https://open.spotify.com/embed/episode/6pMTWzcyttHGy3IdKzak3k)

## Budget an eight-second shot

Native audio is included. Prices in USD per clip, checked [December 23, 2026](https://api.beatapi.io/v1/pricing).

| Tier | 720p | 1080p | 4K | 10 clips at 1080p | Vertex AI comparison for 10 |
|---|---:|---:|---:|---:|---:|
| Lite | $0.15 | $0.25 | $0.75 | $2.50 | $6.40 (60.9% less on BeatAPI) |
| Fast | $0.30 | $0.40 | $0.90 | $4.00 | $9.60 (58.3% less on BeatAPI) |

[Comparison assumptions](https://beatapi.io/blog/google-flow-api) exclude image generation. Failed Veo tasks receive a full automatic refund. A local timeout can leave a billable job running. Save the task ID before polling.

## Queue a clip

Clone this repository into ComfyUI/custom_nodes, set `BEATAPI_API_KEY` on the server and restart ComfyUI. No extra Python dependencies are required. Use a trusted private instance because workflow users can spend the server's credits.

1. Find **Veo 3.1 Video (BeatAPI)** under BeatAPI/video. Describe a shot and select Lite or Fast.
2. Optionally set first_frame_url to a public HTTPS image you control. Connect video_url to a text viewer to see the result.
3. Enable confirm_charge and queue once. The node waits for the remote task, returning task_id and video_url as strings. It does not download video files.
4. If polling times out, copy the task ID from the server log into resume_id and queue with confirm_charge off. This checks the existing task without creating another one.

A cached output may be reused for unchanged inputs. Change the prompt to request a different take.

## Local verification

Run `python -m unittest discover -s tests` for mocked submission and resume tests. No paid rendering is required.

## Video examples

[Veo 3.1 Prompts & Google Flow Video Prompts](https://github.com/BeatAPI/awesome-veo-3-1-prompts) features 220 community video cases, including 40 with creator prompt excerpts.

MIT license.
