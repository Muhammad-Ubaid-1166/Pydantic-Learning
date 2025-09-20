from pydantic import BaseModel
from typing import List

class Lesson(BaseModel):
    lesson_id: int
    topic: str

class Module(BaseModel):
    module_id: int
    name: str
    lessons: List[Lesson]  # Fixed: renamed from 'Lessons' to lowercase for consistency

class Course(BaseModel):
    course_id: int
    title: str
    modules: List[Module]

# Create lesson instances
lesson = Lesson(lesson_id=123, topic="Pydantic Basics")

# Create module instance (with list of lessons)
module = Module(module_id=1, name="Introduction to Pydantic", lessons=[lesson])

# Create course instance (with list of modules)
course = Course(course_id=1122, title="PYDANTIC_COURSE", modules=[module])

# Display outputs
print("Lesson:")
print(lesson)

print("\nModule:")
print(module)

print("\nCourse:")
print(course)   