"""Video generation skill for Gemini API.

Handles video generation and extension requests with duration validation.
"""

import argparse
import sys
from typing import Optional


def generate_video(
    clip_path: str,
    duration: Optional[str] = None,
    extend_video: bool = False,
) -> dict:
    """Generate or extend a video.

    Args:
        clip_path: Path to the input video clip.
        duration: Desired duration (e.g. "5s", "10s").
        extend_video: Whether to extend the clip instead of generating new.

    Returns:
        Dict with generation result metadata.

    Raises:
        ValueError: If duration is outside the 3-10 second range for extensions.
    """
    if extend_video and duration:
        # Enforce 3-10s cap for video extensions (issue #128)
        num = int(duration.rstrip("sS"))
        if num < 3 or num > 10:
            raise ValueError(
                f"Video extension supports 3 to 10 seconds maximum (got {duration})."
            )

    # Placeholder for actual generation logic
    result = {
        "clip_path": clip_path,
        "duration": duration,
        "extend_video": extend_video,
        "status": "queued",
    }
    return result


def main():
    """CLI entrypoint for video generation."""
    parser = argparse.ArgumentParser(
        description="Generate or extend videos for Gemini API"
    )
    parser.add_argument(
        "clip_path", help="Path to the input video clip"
    )
    parser.add_argument(
        "--duration",
        default=None,
        help="Desired duration (3s-10s per turn, e.g. '5s')",
    )
    parser.add_argument(
        "--extend",
        action="store_true",
        default=False,
        help="Extend the clip instead of generating new video",
    )

    args = parser.parse_args()

    try:
        result = generate_video(
            clip_path=args.clip_path,
            duration=args.duration,
            extend_video=args.extend,
        )
        print(f"Video generation queued: {result}")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
