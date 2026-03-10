from moviepy import ImageClip, AudioFileClip, concatenate_videoclips, vfx

from config.settings import *


def build_video(slides, audios, output_path):

    clips = []
    audio_clips = []
    final = None

    scene_count = min(len(slides), len(audios))

    if scene_count == 0:
        print("No slides or audio found. Nothing to render.")
        return

    if len(slides) != len(audios):
        print(f"Warning: slide/audio count mismatch. Rendering {scene_count} scenes.")

    try:
        for audio in audios[:scene_count]:
            audio_clips.append(AudioFileClip(audio))

        min_audio_duration = min(clip.duration for clip in audio_clips)
        transition = min(SCENE_CROSSFADE, max(min_audio_duration * 0.25, 0))

        if scene_count < 2:
            transition = 0

        for i, (slide, audio_clip) in enumerate(zip(slides[:scene_count], audio_clips)):

            extra_tail = transition if i < scene_count - 1 else 0
            display_duration = audio_clip.duration + extra_tail

            image_clip = ImageClip(slide).with_duration(display_duration)

            image_clip = image_clip.with_effects(
                [
                    vfx.Resize(
                        lambda t, d=display_duration: 1 + (MOTION_ZOOM_SCALE * (t / max(d, 0.001)))
                    ),
                    vfx.Crop(
                        width=VIDEO_WIDTH,
                        height=VIDEO_HEIGHT,
                        x_center=VIDEO_WIDTH // 2,
                        y_center=VIDEO_HEIGHT // 2,
                    ),
                ]
            )

            if i > 0 and transition > 0:
                image_clip = image_clip.with_effects([vfx.CrossFadeIn(transition)])

            image_clip = image_clip.with_audio(audio_clip)
            clips.append(image_clip)

        final = concatenate_videoclips(
            clips,
            method="compose",
            padding=(-transition if transition > 0 else 0),
        )

        final.write_videofile(
            output_path,
            fps=FPS
        )
    except Exception as e:
        print("Video rendering failed:", e)
    finally:
        if final is not None:
            final.close()

        for clip in clips:
            clip.close()

        for audio_clip in audio_clips:
            audio_clip.close()
