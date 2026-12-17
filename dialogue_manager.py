
"""
CareerMate Phase 2 - Dialogue Manager

Handles:
1. Conversation management
2. Intent-based responses
3. Follow-up questions
4. Local career guidance
5. Contextual explanations

No external AI APIs are used.
"""

from intent_recognition import normalize_text
from knowledge_base import get_topic
from inference_engine import InferenceEngine
from explanation import explain_result, format_explanation
import re

conversation_history = []
pending_question = None
last_answer = None


def _parse_logic_query(message):
    """Map explicit fact/rule questions to predicates already in the KB."""
    text = normalize_text(message)

    # Examples: "does Sath know Python?", "Sath knows Java"
    match = re.search(r"(?:does\s+)?([a-z][a-z0-9_]*)\s+know(?:s)?\s+([a-z][a-z0-9+#.]*)", text)
    if match:
        person, skill = match.groups()
        return ("knows", person.capitalize(), skill.upper() if skill in {"sql", "html", "css"} else skill.capitalize())

    # Examples: "is Sath eligible for Software Developer?"
    match = re.search(r"(?:is|can)\s+([a-z][a-z0-9_]*)\s+(?:eligible|qualified)\s+(?:for|as)\s+(.+)", text)
    if match:
        person, role = match.groups()
        role = " ".join(word.capitalize() for word in role.split())
        return ("eligible", person.capitalize(), role)

    return None


def get_response(message, intent):
    global pending_question, last_answer

    original_message = message.strip()
    message = normalize_text(original_message)

    # Logic-query integration: natural-language questions supported by the
    # currently loaded knowledge base are answered through the inference engine.
    logic_query = _parse_logic_query(message)
    if logic_query is not None:
        engine = InferenceEngine()
        logic_result = engine.backward_chain(logic_query)
        explanation = explain_result(
            logic_query, logic_result, engine.proof_trace, method="backward"
        )
        answer = (
            f"Inference result: {'YES' if logic_result else 'NO'}\n"
            f"Query: {logic_query}\n"
            f"{explanation['reason']}\n\n"
            f"{explanation['tree_text']}"
        )
        conversation_history.append({"user": original_message, "intent": intent})
        conversation_history.append({"bot": answer, "inference": explanation})
        last_answer = "inference"
        return answer

    conversation_history.append({
        "user": original_message,
        "intent": intent
    })

    # --------------------------------
    # 1. Explanation requests
    # --------------------------------

    if intent == "why":

        explanations = {
            "resume": (
                "These resume sections are important because recruiters "
                "need to understand your education, technical skills, "
                "projects, achievements and experience."
            ),

            "skills": (
                "These skills are recommended because programming, "
                "databases, development tools and problem-solving "
                "form the foundation of software development."
            ),

            "roadmap": (
                "The roadmap follows a learning sequence. First build "
                "fundamentals, then practise technical concepts, "
                "develop projects and prepare for interviews."
            ),

            "interview": (
                "Interview preparation covers technical knowledge, "
                "problem-solving and communication because employers "
                "evaluate both technical ability and explanation skills."
            )
        }

        answer = explanations.get(
            last_answer,
            "My recommendations are based on the locally stored "
            "CareerMate knowledge base and predefined career guidance rules."
        )

        conversation_history.append({"bot": answer})
        return answer

    # --------------------------------
    # 2. Greeting
    # --------------------------------

    if intent == "greeting":
        pending_question = None
        last_answer = None

        answer = (
            "Hello! Welcome to CareerMate. I can help with resumes, "
            "job matching, technical skills, career roadmaps and "
            "interview preparation. What would you like help with?"
        )

    # --------------------------------
    # 3. Help
    # --------------------------------

    elif intent == "help":

        answer = (
            "I can help you with:\n"
            "1. Resume improvement\n"
            "2. Job matching\n"
            "3. Technical skill development\n"
            "4. Career roadmaps\n"
            "5. Interview preparation\n"
            "6. Explanations of recommendations\n"
            "You can ask me questions about any of these topics."
        )

    # --------------------------------
    # 4. Resume improvement
    # --------------------------------

    elif intent == "resume_review":

        pending_question = "resume"
        last_answer = "resume"

        answer = (
            "To improve your resume, follow these suggestions:\n\n"
            "1. Add clear contact information.\n"
            "2. Write a short professional summary.\n"
            "3. Include your education and academic achievements.\n"
            "4. List relevant technical skills.\n"
            "5. Add 2-3 practical projects with technologies used.\n"
            "6. Include internships, certifications and publications "
            "where relevant.\n"
            "7. Use action verbs and measurable achievements.\n"
            "8. Keep the formatting clean and professional.\n\n"
            "Would you like help improving your projects or technical skills?"
        )

    # --------------------------------
    # 5. Job matching
    # --------------------------------

    elif intent == "job_match":

        pending_question = "job_match"
        last_answer = "job_match"

        answer = (
            "CareerMate compares your resume with a job description "
            "to identify matching skills and missing skills.\n\n"
            "Please open the Resume Matcher section, upload your "
            "PDF resume and enter the job description to calculate "
            "your matching results."
        )

    # --------------------------------
    # 6. Technical skills
    # --------------------------------

    elif intent == "skills":

        pending_question = "skills"
        last_answer = "skills"

        # Python-specific guidance
        if "python" in message:

            answer = (
                "For a Python Developer, focus on these skills:\n\n"
                "1. Python fundamentals and OOP concepts.\n"
                "2. Data structures and algorithms.\n"
                "3. SQL and database management.\n"
                "4. Flask, Django or FastAPI.\n"
                "5. REST API development.\n"
                "6. Git and GitHub.\n"
                "7. Exception handling and debugging.\n"
                "8. Problem-solving skills.\n\n"
                "Practical suggestion: Build a Python web application "
                "using FastAPI and MySQL."
            )

        # Java-specific guidance
        elif "java" in message:

            answer = (
                "For a Java Developer, focus on:\n\n"
                "1. Core Java and OOP concepts.\n"
                "2. Collections Framework.\n"
                "3. Exception handling.\n"
                "4. JDBC and MySQL.\n"
                "5. Spring Boot.\n"
                "6. REST APIs.\n"
                "7. Data structures and algorithms.\n"
                "8. Git and GitHub.\n\n"
                "Practical suggestion: Build a Java-based "
                "database management application."
            )

        # Web development
        elif "web" in message or "frontend" in message:

            answer = (
                "For Web Development, learn:\n\n"
                "1. HTML for webpage structure.\n"
                "2. CSS for styling.\n"
                "3. JavaScript for interactivity.\n"
                "4. React for frontend development.\n"
                "5. REST APIs.\n"
                "6. Backend development.\n"
                "7. SQL databases.\n"
                "8. Git and GitHub.\n\n"
                "Build a responsive website to practise these skills."
            )

        else:

            topics = get_topic("skills")

            answer = (
                "Important software development skill areas include: "
                + ", ".join(topics)
                + ".\n\nYou can ask about a specific language, "
                "such as Python, Java or web development."
            )

    # --------------------------------
    # 7. Career roadmap
    # --------------------------------

    elif intent == "roadmap":

        pending_question = "roadmap"
        last_answer = "roadmap"

        answer = (
            "Here is a general software developer roadmap:\n\n"
            "1. Learn a programming language.\n"
            "2. Understand data structures and algorithms.\n"
            "3. Learn DBMS and SQL.\n"
            "4. Study object-oriented programming.\n"
            "5. Learn Git and GitHub.\n"
            "6. Build practical projects.\n"
            "7. Practise coding problems.\n"
            "8. Prepare for technical interviews.\n\n"
            "Which role are you interested in: Python Developer, "
            "Java Developer or Web Developer?"
        )

    # --------------------------------
    # 8. Interview preparation
    # --------------------------------

    elif intent == "interview":

        pending_question = "interview"
        last_answer = "interview"

        answer = (
            "To prepare for placements, focus on:\n\n"
            "1. Programming fundamentals.\n"
            "2. Data structures and algorithms.\n"
            "3. DBMS and SQL.\n"
            "4. Operating Systems.\n"
            "5. Computer Networks.\n"
            "6. Object-Oriented Programming.\n"
            "7. Project explanations.\n"
            "8. HR and communication questions.\n\n"
            "Practise coding problems regularly and prepare "
            "to explain your projects confidently."
        )

    # --------------------------------
    # 9. Follow-up questions
    # --------------------------------

    elif pending_question and intent == "unknown":

        topic = pending_question
        pending_question = None

        if topic == "resume":

            answer = (
                f"Regarding {original_message}, include relevant "
                "details, practical projects, technologies used "
                "and measurable achievements in your resume."
            )

        elif topic == "skills":

            answer = (
                f"For {original_message}, start with the fundamentals, "
                "practise regularly, solve problems and build "
                "small projects to strengthen your knowledge."
            )

        elif topic == "roadmap":

            answer = (
                f"For becoming a {original_message}, learn the "
                "fundamentals, practise programming, develop "
                "relevant technical skills and build projects."
            )

        elif topic == "interview":

            answer = (
                f"For a {original_message} interview, prepare "
                "relevant concepts, practise questions and "
                "improve your communication."
            )

        elif topic == "job_match":

            answer = (
                "Please use the Resume Matcher section to upload "
                "your resume and enter the job description."
            )

        else:

            answer = "Could you provide more details?"

        last_answer = topic

    # --------------------------------
    # 10. Unknown question
    # --------------------------------

    else:

        answer = (
            "I'm sorry, I couldn't identify that question.\n\n"
            "I can help with resume improvement, job matching, "
            "technical skills, career roadmaps and interview preparation.\n\n"
            "Try asking: What skills are required for a Python developer?"
        )

    conversation_history.append({"bot": answer})
    return answer


def get_conversation_history():
    return conversation_history


def clear_conversation():
    global pending_question, last_answer

    conversation_history.clear()
    pending_question = None
    last_answer = None
