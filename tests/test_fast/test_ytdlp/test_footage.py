from pathlib import Path

import pytest
from hamcrest import assert_that, equal_to

from src.domain.fault import Fault
from src.ytdlp.footage import InfoFootage


def test_points_to_first_requested_download():
    assert_that(
        InfoFootage(
            {
                "vcodec": "hevc",
                "requested_downloads": [
                    {"filepath": "tmp/footage-öß/клип 58.mp4"},
                    {"filepath": "tmp/footage-öß/spare-58.webm"},
                ],
            }
        ).file(),
        equal_to(Path("tmp/footage-öß/клип 58.mp4")),
        "The footage must point to the first file the tool downloaded",
    )


def test_points_to_download_when_info_omits_video_codec():
    assert_that(
        InfoFootage({"requested_downloads": [{"filepath": "tmp/odd/  .mkv"}]}).file(),
        equal_to(Path("tmp/odd/  .mkv")),
        "The footage must trust a download whose video codec is unknown",
    )


def test_refuses_file_when_download_has_no_video_stream():
    with pytest.raises(Fault, match="no video stream"):
        InfoFootage(
            {
                "vcodec": "none",
                "acodec": "aac",
                "requested_downloads": [{"filepath": "tmp/slides/7377.m4a"}],
            }
        ).file()
