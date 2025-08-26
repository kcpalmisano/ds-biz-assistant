from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

class SlideCreatorAgent:
    def create_slides(self, summary_text):
        prs = Presentation()

        # Title Slide
        slide_1 = prs.slides.add_slide(prs.slide_layouts[0])
        slide_1.shapes.title.text = "A/B Test Results"
        slide_1.placeholders[1].text = "Automatically generated summary"

        # Summary Slide
        slide_2 = prs.slides.add_slide(prs.slide_layouts[1])
        slide_2.shapes.title.text = "Summary"

        content_shape = slide_2.placeholders[1]
        content_shape.text = summary_text

        # TODO: You could also add a chart slide here with mock data

        prs.save("outputs/presentation.pptx")
        return "Slide deck saved to outputs/presentation.pptx"


