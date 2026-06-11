import os
import json
import google.generativeai as genai
from .models import Question, Submission

# Initialize Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def get_gemini_client():
    if not GEMINI_API_KEY:
        return None
    try:
        # We use gemini-1.5-flash as the fast, modern standard
        model = genai.GenerativeModel("gemini-1.5-flash")
        return model
    except Exception:
        return None

def generate_recommendations(user, submissions):
    """
    Analyzes user submissions and generates customized learning recommendation.
    """
    # 1. Aggregate statistics by topic
    topic_stats = {}
    for sub in submissions:
        topic = sub.question.topic
        if topic not in topic_stats:
            topic_stats[topic] = {"total": 0, "passed": 0, "scores": []}
        topic_stats[topic]["total"] += 1
        if sub.status == 'passed':
            topic_stats[topic]["passed"] += 1
        topic_stats[topic]["scores"].append(sub.score)

    weak_topics = []
    strong_topics = []

    for topic, stats in topic_stats.items():
        avg_score = sum(stats["scores"]) / len(stats["scores"]) if stats["scores"] else 0
        pass_rate = stats["passed"] / stats["total"] if stats["total"] else 0
        
        if avg_score < 70.0 or pass_rate < 0.7:
            weak_topics.append((topic, avg_score))
        else:
            strong_topics.append((topic, avg_score))

    # Identify topics they haven't tried yet
    all_topics = [choice[0] for choice in Question.TOPIC_CHOICES]
    untried_topics = [t for t in all_topics if t not in topic_stats]

    # Create fallback content
    fallback_recommendations = {}
    for topic in all_topics:
        if topic == 'Python':
            fallback_recommendations[topic] = "Practice fundamental concepts like List Comprehensions, Lambda Functions, decorators, and generators. Solve basic problems such as Palindrome and String Reversal."
        elif topic == 'Django':
            fallback_recommendations[topic] = "Focus on the Model-View-Template pattern, QuerySets, Django Admin, and Middleware. Try building a basic CRUD REST API using Django REST Framework."
        elif topic == 'React':
            fallback_recommendations[topic] = "Understand hook lifecycle (useState, useEffect, useContext), props vs state, components routing, and Axios API integrations."
        elif topic == 'JavaScript':
            fallback_recommendations[topic] = "Master ES6 features, Promises, Async/Await, Array methods (map, filter, reduce), closures, and prototype inheritance."
        elif topic == 'SQL':
            fallback_recommendations[topic] = "Practice writing SELECT queries, JOINs (INNER, LEFT, RIGHT), GROUP BY, HAVING, and indexing concepts for query performance."
        elif topic == 'Data Structures':
            fallback_recommendations[topic] = "Revise arrays, linked lists, stacks, queues, hash maps, and binary trees. Learn how to optimize search/insert operations."
        elif topic == 'Algorithms':
            fallback_recommendations[topic] = "Master sorting (Quick Sort, Merge Sort), searching (Binary Search), recursion, and dynamic programming."
        else:
            fallback_recommendations[topic] = "Focus on basics and attempt mock exercises frequently to increase your accuracy and response speed."

    # Try Gemini
    model = get_gemini_client()
    if model:
        try:
            stats_summary = {
                "weak_topics": [t[0] for t in weak_topics],
                "strong_topics": [t[0] for t in strong_topics],
                "untried_topics": untried_topics,
                "history": [{"topic": s.question.topic, "status": s.status, "score": s.score} for s in submissions[-10:]]
            }
            
            prompt = f"""
            You are an expert AI Interview Coach. Analyze the user's coding practice statistics:
            {json.dumps(stats_summary, indent=2)}
            
            Provide a personalized study plan for the candidate. Focus on weak topics and suggest specific practice paths. 
            Format the response as a valid JSON object with the keys:
            - "summary": A brief analysis of their strengths and weaknesses.
            - "weaknesses": A list of topics they need to work on.
            - "study_plan": A bullet-pointed list of specific tasks/lessons they should complete this week.
            - "suggested_topics": A list of top 3 topics they should practice next.
            
            Keep the text concise and helpful. Return ONLY valid JSON, no markdown code block surrounding, just raw JSON.
            """
            
            response = model.generate_content(prompt)
            res_text = response.text.strip()
            
            # Clean up markdown code block if LLM ignored instructions
            if res_text.startswith("```json"):
                res_text = res_text[7:]
            if res_text.endswith("```"):
                res_text = res_text[:-3]
            res_text = res_text.strip()
            
            return json.loads(res_text)
        except Exception:
            pass # Fall back to rule-based system below

    # Rule-Based Fallback
    rec_list = []
    for t, score in weak_topics[:3]:
        rec_list.append(f"Focus on **{t}** (Current average score: {round(score, 1)}%). {fallback_recommendations.get(t, '')}")
    for t in untried_topics[:2]:
        rec_list.append(f"Explore untried topic **{t}**: Practice easy questions to build initial confidence.")
    
    if not rec_list:
        rec_list.append("Great job! You have passed all attempted topics. We recommend taking a hard-level Algorithm mock interview next to test your speed under pressure.")

    return {
        "summary": f"Based on your solving history, your primary strength is in {', '.join([t[0] for t in strong_topics[:2]]) or 'general solving'}. You can improve by focusing on your weak and untried areas.",
        "weaknesses": [t[0] for t in weak_topics],
        "study_plan": rec_list,
        "suggested_topics": [t[0] for t in weak_topics[:2]] + untried_topics[:2]
    }


def evaluate_mock_interview(interview_type, q_and_a):
    """
    Evaluates candidate's responses in a mock interview.
    q_and_a list of dict: [{"question_id": 123, "question": "...", "answer": "..."}]
    """
    enriched_qa = []
    for qa in q_and_a:
        q_id = qa.get("question_id")
        q_text = qa.get("question", "")
        a_text = qa.get("answer", "").strip()
        question = None
        
        try:
            question = Question.objects.get(id=q_id)
            q_type = question.question_type
            correct_ans = question.answer
            test_cases = question.test_cases
            topic = question.topic
            difficulty = question.difficulty
        except (Question.DoesNotExist, ValueError):
            q_type = 'text'
            correct_ans = ""
            test_cases = []
            topic = ""
            difficulty = ""
            
        enriched_qa.append({
            "question_id": q_id,
            "title": question.title if question else "",
            "description": q_text,
            "question_type": q_type,
            "topic": topic,
            "difficulty": difficulty,
            "candidate_answer": a_text,
            "expected_correct_answer": correct_ans,
            "test_cases": test_cases
        })

    model = get_gemini_client()
    
    if model:
        try:
            prompt = f"""
            You are an expert tech/HR interviewer. Evaluate the candidate's answers in this {interview_type} mock interview.
            Below are the questions, the candidate's answers, and the expected correct answers / test cases.
            
            {json.dumps(enriched_qa, indent=2)}
            
            Evaluate each question response:
            - If the candidate_answer is blank, empty, or is 'No answer provided.', grade it strictly 0.
            - If it's a multiple choice question (question_type is "multiple_choice"), check if the candidate_answer matches the expected_correct_answer (or option text). Grade it strictly (100 if correct, 0 if incorrect).
            - If it's a coding question, check if the candidate's code is correct, logical, handles edge cases, and satisfies the description / test cases compared to the expected solution. If the candidate submitted only the empty starter code stub or empty input, score it strictly 0.
            - If it's a behavioral/text question, evaluate the depth, structure (e.g. STAR method), and relevance.
            
            Provide an overall score out of 100, general feedback, and per-question evaluations.
            Format the response as a valid JSON object with the keys:
            - "score": An integer between 0 and 100.
            - "feedback": A summary of their overall performance, highlighting strengths and major areas for improvement.
            - "questions": A list of objects matching the input questions, each with:
                - "question": The question text or description.
                - "answer": The candidate's answer.
                - "evaluation": Specific critique of their answer and whether it was correct.
                - "model_answer": A high-quality model response for their reference.
                - "score": An integer between 0 and 100 representing the score for this question.
            
            Return ONLY the valid JSON, no surrounding markdown wrappers.
            """
            
            response = model.generate_content(prompt)
            res_text = response.text.strip()
            
            if res_text.startswith("```json"):
                res_text = res_text[7:]
            if res_text.endswith("```"):
                res_text = res_text[:-3]
            res_text = res_text.strip()
            
            res_dict = json.loads(res_text)
            
            # Programmatic verification and metrics calculation
            evaluated_questions = res_dict.get("questions", [])
            overall_score = 0
            for idx, eq in enumerate(evaluated_questions):
                # Ensure each question has a score
                if "score" not in eq:
                    eq["score"] = 50
                
                # Check for no answer
                cand_ans = q_and_a[idx].get("answer", "").strip() if idx < len(q_and_a) else eq.get("answer", "").strip()
                if not cand_ans or cand_ans.lower() == "no answer provided.":
                    eq["score"] = 0
                    eq["evaluation"] = "No answer was provided for this question."
                
                overall_score += eq["score"]
            
            avg_score = int(overall_score / len(evaluated_questions)) if evaluated_questions else 0
            passed_count = sum(1 for eq in evaluated_questions if eq.get("score", 0) >= 70)
            
            res_dict["score"] = avg_score
            res_dict["passed_count"] = passed_count
            res_dict["total_questions"] = len(q_and_a)
            res_dict["questions"] = evaluated_questions
            return res_dict
        except Exception:
            pass # Fall back to rule-based evaluation below

    # Rule-Based Fallback (Offline Mode / No API Key)
    overall_score = 0
    evaluated_questions = []
    
    for qa in q_and_a:
        q_id = qa.get("question_id")
        q_text = qa.get("question", "")
        a_text = qa.get("answer", "").strip()
        
        try:
            question = Question.objects.get(id=q_id)
            q_type = question.question_type
            correct_ans = question.answer
            test_cases = question.test_cases
            topic = question.topic
        except (Question.DoesNotExist, ValueError):
            q_type = 'text'
            correct_ans = ""
            test_cases = []
            topic = ""
            
        q_score = 40
        evaluation_text = ""
        model_answer = correct_ans or "Provide a structured response using the STAR method."

        if not a_text or a_text.lower() == "no answer provided.":
            q_score = 0
            evaluation_text = "No answer was provided for this question."
        elif q_type == 'multiple_choice':
            is_correct = a_text.lower().strip() == correct_ans.lower().strip()
            q_score = 100 if is_correct else 0
            evaluation_text = "Correct choice! Selected option matches the answer." if is_correct else f"Incorrect choice. You selected: '{a_text}'. The correct answer is: '{correct_ans}'."
        elif q_type == 'coding':
            from .runner import run_code
            parts = correct_ans.split('\n# --- SOLUTION ---\n')
            solution = parts[1] if len(parts) > 1 else correct_ans
            
            # Determine programming language based on topic
            lang = 'python'
            topic_lower = topic.lower()
            if topic_lower in ['javascript', 'react']:
                lang = 'javascript'
            elif topic_lower == 'sql':
                lang = 'sql'
            elif topic_lower == 'html':
                lang = 'html'
            elif topic_lower == 'css':
                lang = 'css'
                
            run_result = run_code(a_text, lang, test_cases)
            q_score = run_result["score"]
            status = run_result["status"]
            evaluation_text = f"Code execution status: {status.upper()}. Test cases passed: {q_score}%. "
            if run_result.get("error_message"):
                evaluation_text += f"Error: {run_result['error_message']}"
            else:
                evaluation_text += "Your code passed all automated test checks."
            model_answer = solution
        else:
            words = len(a_text.split())
            if words > 10:
                q_score += 30
            if words > 30:
                q_score += 30
            keywords = ["python", "django", "react", "javascript", "sql", "architecture", "leadership", "project", "team"]
            matched_kws = [kw for kw in keywords if kw in a_text.lower()]
            q_score += min(len(matched_kws) * 5, 20)
            q_score = min(q_score, 100)
            evaluation_text = f"Your response has {words} words. It {'is a detailed response' if words > 25 else 'could be more detailed with concrete examples'}. Keywords mentioned: {', '.join(matched_kws) if matched_kws else 'none'}."
            
        overall_score += q_score
        
        evaluated_questions.append({
            "question": q_text,
            "answer": a_text,
            "evaluation": evaluation_text,
            "model_answer": model_answer,
            "score": q_score
        })
        
    avg_score = int(overall_score / len(q_and_a)) if q_and_a else 0
    passed_count = sum(1 for eq in evaluated_questions if eq.get("score", 0) >= 70)
    
    return {
        "score": avg_score,
        "feedback": f"Your mock interview session completed with an average score of {avg_score}%. You demonstrate decent basic knowledge, but we recommend expanding your descriptions with concrete project examples and using the STAR framework to structure your answers.",
        "passed_count": passed_count,
        "total_questions": len(q_and_a),
        "questions": evaluated_questions
    }
