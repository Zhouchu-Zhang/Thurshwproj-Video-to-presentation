1. Introduction

1.1 Purpose
The purpose of this system is to convert a video containing presentation content into a markdown / Marp presentation automatically.

1.2 Scope
The system allows a user to upload a video, extract representative frames, detect presentation borders, select useful slides, recognize slide text, and export the result as markdown / Marp.

1.3 Intended users
Student
Teacher
Engineer / presenter

2. Overall description

2.1 Product perspective
The product is a standalone desktop application or REST service that transforms video content into presentation slides in markdown / Marp format. The project goal in the course materials is explicitly defined as “Recognition → Video → Presentation in md / marp.”

2.2 Product functions
Upload video file
Read frames from the video
Detect presentation borders
Select candidate slide frames
Recognize text content from slides
Generate markdown / Marp presentation
Save result to file

2.3 User characteristics
Users have basic computer skills and can upload files and review generated content.

2.4 Constraints
Input should be a readable video file
Slide content must be sufficiently visible
Recognition accuracy depends on video quality
The first version may use mock OCR instead of full OCR

2.5 Assumptions and dependencies
OpenCV or similar library is available for frame processing
Markdown / Marp export is sufficient for presentation output
The first prototype may require manual border selection

3. Specific requirements

Functional requirements

FR1. The system shall allow the user to upload a video file.
FR2. The system shall read frames from the uploaded video.
FR3. The system shall detect or allow selecting presentation borders.
FR4. The system shall extract slide candidate frames.
FR5. The system shall recognize slide content from frames.
FR6. The system shall generate markdown / Marp text.
FR7. The system shall save the generated presentation to a file.

Non-functional requirements

NFR1. The system should process a short demo video within 1 minute.
NFR2. The interface should be simple and understandable.
NFR3. The exported markdown should be human-editable.
NFR4. The system should gracefully handle missing files or empty videos.