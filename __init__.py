from .beatapi_google_flow import video, wait


class BeatVeo:
    CATEGORY = "BeatAPI/video"
    FUNCTION = "run"
    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("task_id", "video_url")
    OUTPUT_NODE = True

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {
            "prompt": ("STRING", {"multiline": True}),
            "quality": (["lite", "fast"],),
            "resolution": (["720p", "1080p", "4K"],),
            "confirm_charge": ("BOOLEAN", {"default": False}),
        }, "optional": {
            "first_frame_url": ("STRING", {"default": ""}),
            "resume_id": ("STRING", {"default": ""})
        }}

    def run(self, prompt, quality, resolution, confirm_charge, first_frame_url="", resume_id=""):
        tid = resume_id.strip()
        if not tid:
            if confirm_charge is not True:
                raise ValueError("Enable confirm_charge to create a paid clip")
            tid = video(prompt, quality, resolution, first_frame_url.strip())["id"]
            print("BeatAPI video task", tid)
        url = next(m["url"] for m in wait(tid) if m.get("type") == "video")
        return {"ui": {"text": [tid, url]}, "result": (tid, url)}


NODE_CLASS_MAPPINGS = {"BeatApiVeo31Flow": BeatVeo}
NODE_DISPLAY_NAME_MAPPINGS = {"BeatApiVeo31Flow": "Veo 3.1 Video (BeatAPI)"}
