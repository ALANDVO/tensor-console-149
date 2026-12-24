"""Tests for video duration cap enforcement (issue #128)."""

from gemini_skills.api.generate_video import generate_video


def test_extend_with_valid_duration_3s():
    """3s is the lower bound, should succeed."""
    result = generate_video("/tmp/clip.mp4", duration="3s", extend_video=True)
    assert result["status"] == "queued"


def test_extend_with_valid_duration_10s():
    """10s is the upper bound, should succeed."""
    result = generate_video("/tmp/clip.mp4", duration="10s", extend_video=True)
    assert result["status"] == "queued"


def test_extend_with_invalid_duration_15s():
    """15s exceeds upper bound, should raise ValueError."""
    try:
        generate_video("/tmp/clip.mp4", duration="15s", extend_video=True)
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "3 to 10 seconds maximum" in str(e)


def test_extend_with_invalid_duration_2s():
    """2s is below lower bound, should raise ValueError."""
    try:
        generate_video("/tmp/clip.mp4", duration="2s", extend_video=True)
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "3 to 10 seconds maximum" in str(e)


def test_extend_with_invalid_duration_1s():
    """1s is below lower bound, should raise ValueError."""
    try:
        generate_video("/tmp/clip.mp4", duration="1s", extend_video=True)
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "3 to 10 seconds maximum" in str(e)


def test_non_extend_unaffected_by_cap():
    """Non-extend mode should accept any duration without error."""
    result = generate_video("/tmp/clip.mp4", duration="15s", extend_video=False)
    assert result["status"] == "queued"


def test_no_duration_no_error():
    """No duration specified should not error."""
    result = generate_video("/tmp/clip.mp4", extend_video=True)
    assert result["status"] == "queued"
