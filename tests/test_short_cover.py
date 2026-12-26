"""No live credentials, cloud renders, paid calls or video uploads."""
from pathlib import Path
from unittest import TestCase
from unittest.mock import Mock, patch
import short_cover as cover


class ShortCover(TestCase):
    def setUp(self):
        self.video = "ABCdef_1234"
        self.service = Mock()
        self.reader = self.service.videos.return_value.list.return_value.execute
        self.setter = self.service.thumbnails.return_value.set
        self.args = self.service, "m", self.video, "master.mp4", "The Two Tickets"
        for target in ('render', 'time.sleep'):
            ctx = patch('short_cover.' + target)
            ctx.start()
            self.addCleanup(ctx.stop)
        summary = patch.dict(cover.os.environ, GITHUB_STEP_SUMMARY='')
        summary.start()
        self.addCleanup(summary.stop)

    def response(self, status):
        return dict(items=[dict(id=self.video, processingDetails=dict(processingStatus=status))])

    def test_one_cover_after_processing_and_only_for_the_uploaded_id(self):
        self.reader.side_effect = [dict(items=[]), self.response("processing"), self.response("succeeded")]
        self.setter.return_value.execute.return_value = dict(items=[{"default": {}}])
        with patch('googleapiclient.http.MediaFileUpload') as media:
            self.assertEqual(cover.attach(*self.args), 'accepted')
            self.assertEqual(self.reader.call_count, 3)
            media.assert_called_once_with(str(Path('cover-output') / (self.video+'.jpg')),
                                          mimetype="image/jpeg", resumable=False)
            self.setter.assert_called_once_with(videoId=self.video, media_body=media.return_value)
            self.setter.return_value.execute.assert_called_once_with(num_retries=0)
        self.service.videos.return_value.insert.assert_not_called()

    def test_wrong_id_processing_and_missing_access_never_upload(self):
        for result, expected in [(dict(items=[{'id':'other'}]), 'id_mismatch'),
                                 (self.response("failed"), 'processing_failed'),
                                 (self.response("processing"), 'processing_timeout')]:
            self.reader.return_value = result
            self.assertEqual(cover.attach(*self.args), expected)
        with patch.object(cover, 'processing_reader', side_effect=RuntimeError):
            creds = Mock(granted_scopes=['https://www.googleapis.com/auth/youtube.upload'])
            self.assertEqual(cover.attach(*self.args, upload_credentials=creds), 'read_access_RuntimeError')
        self.setter.assert_not_called()
        self.service.videos.return_value.insert.assert_not_called()

    def test_render_or_youtube_error_does_not_retry_video(self):
        with patch.object(cover, 'render', side_effect=OSError):
            self.assertEqual(cover.attach(*self.args), "render_OSError")
        self.reader.return_value = self.response("succeeded")
        with patch('googleapiclient.http.MediaFileUpload'):
            self.setter.return_value.execute.side_effect = OSError()
            self.assertEqual(cover.attach(*self.args), 'thumbnail_set_OSError')
        self.setter.assert_called_once()
        self.service.videos.return_value.insert.assert_not_called()
