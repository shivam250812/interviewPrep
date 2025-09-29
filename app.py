import streamlit as st
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from typing import List, Dict

# Load environment variables
load_dotenv()

# Configure Streamlit page
st.set_page_config(
    page_title="Interview Prep Chatbot",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

class InterviewPrepBot:
    """Main class for the Interview Prep Chatbot"""
    
    def __init__(self):
        self.llm = None
        self.question_chain = None
        self.answer_chain = None
        self._setup_llm()
        self._setup_chains()
    
    def _setup_llm(self):
        """Initialize the language model"""
        # Try to get API key from environment or Streamlit secrets
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key and hasattr(st, 'secrets'):
            try:
                api_key = st.secrets["OPENAI_API_KEY"]
            except:
                pass
        
        if not api_key:
            st.error("⚠️ OpenAI API key not found. Please set OPENAI_API_KEY in your .env file or Streamlit secrets.")
            st.stop()
        
        self.llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0.7,
            openai_api_key=api_key
        )
    
    def _setup_chains(self):
        """Setup LangChain chains for question and answer generation"""
        
        # Question generation prompt
        question_prompt = PromptTemplate(
            input_variables=["job_role", "job_description"],
            template="""
            You are an experienced hiring manager creating interview questions for a {job_role} position.
            
            Job Description:
            {job_description}
            
            Generate 8-10 relevant interview questions that would effectively assess a candidate for this role. 
            Include a mix of:
            - Technical/role-specific questions
            - Behavioral questions
            - Situational questions
            - Questions about experience and skills mentioned in the job description
            
            Format your response as a numbered list with clear, concise questions.
            Make sure each question is specific to the role and requirements mentioned.
            """
        )
        
        # Answer generation prompt
        answer_prompt = PromptTemplate(
            input_variables=["job_role", "job_description", "question"],
            template="""
            You are a professional career coach helping someone prepare for a {job_role} interview.
            
            Job Description:
            {job_description}
            
            Interview Question:
            {question}
            
            Provide a well-structured model answer that:
            - Directly addresses the question
            - Uses the STAR method where appropriate (Situation, Task, Action, Result)
            - Incorporates relevant skills and experiences for this role
            - Shows enthusiasm and cultural fit
            - Is concise but comprehensive (2-3 paragraphs)
            
            Make the answer sound natural and authentic, not robotic.
            """
        )
        
        # Create chains
        self.question_chain = LLMChain(llm=self.llm, prompt=question_prompt)
        self.answer_chain = LLMChain(llm=self.llm, prompt=answer_prompt)
    
    def generate_questions(self, job_role: str, job_description: str) -> str:
        """Generate interview questions for the given role and description"""
        try:
            response = self.question_chain.run(
                job_role=job_role,
                job_description=job_description
            )
            return response
        except Exception as e:
            st.error(f"Error generating questions: {str(e)}")
            return ""
    
    def generate_answer(self, job_role: str, job_description: str, question: str) -> str:
        """Generate a model answer for a specific question"""
        try:
            response = self.answer_chain.run(
                job_role=job_role,
                job_description=job_description,
                question=question
            )
            return response
        except Exception as e:
            st.error(f"Error generating answer: {str(e)}")
            return ""

def main():
    """Main Streamlit application"""
    
    # Title and header
    st.title("🎯 Interview Prep Chatbot")
    st.markdown("""
    **Get tailored interview questions and model answers for any job role!**
    
    This AI-powered tool helps you prepare for interviews by generating relevant questions 
    based on the specific job role and description, plus provides sample answers to help you practice.
    """)
    
    # Initialize the chatbot
    if 'bot' not in st.session_state:
        st.session_state.bot = InterviewPrepBot()
    
    # Input section
    st.header("📝 Job Details")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        job_role = st.text_input(
            "Job Role",
            placeholder="e.g., Software Engineer, Marketing Manager",
            help="Enter the specific job title you're preparing for"
        )
    
    with col2:
        job_description = st.text_area(
            "Job Description",
            placeholder="Paste the complete job description here...",
            height=150,
            help="Include responsibilities, requirements, and qualifications"
        )
    
    # Generate questions button
    generate_btn = st.button(
        "🚀 Generate Interview Questions",
        type="primary",
        disabled=not (job_role and job_description)
    )
    
    if generate_btn and job_role and job_description:
        with st.spinner("🤖 Generating tailored interview questions..."):
            questions_text = st.session_state.bot.generate_questions(job_role, job_description)
            
            if questions_text:
                # Store in session state
                st.session_state.questions_text = questions_text
                st.session_state.job_role = job_role
                st.session_state.job_description = job_description
                
                # Parse questions into a list
                questions = [q.strip() for q in questions_text.split('\n') if q.strip() and any(c.isdigit() for c in q[:3])]
                st.session_state.questions = questions
    
    # Display questions and answers
    if 'questions' in st.session_state and st.session_state.questions:
        st.header("❓ Interview Questions")
        st.markdown(f"**Role:** {st.session_state.job_role}")
        
        for i, question in enumerate(st.session_state.questions):
            with st.expander(f"Question {i+1}: {question}", expanded=False):
                st.write(question)
                
                # Answer generation button for each question
                answer_key = f"answer_{i}"
                get_answer_btn = st.button(
                    f"💡 Get Model Answer",
                    key=f"btn_{i}",
                    help="Generate a sample answer for this question"
                )
                
                if get_answer_btn:
                    with st.spinner("✍️ Crafting model answer..."):
                        answer = st.session_state.bot.generate_answer(
                            st.session_state.job_role,
                            st.session_state.job_description,
                            question
                        )
                        if answer:
                            st.session_state[answer_key] = answer
                
                # Display answer if available
                if answer_key in st.session_state:
                    st.markdown("**📋 Model Answer:**")
                    st.info(st.session_state[answer_key])
    
    # Sidebar with tips
    with st.sidebar:
        st.header("💡 Interview Tips")
        st.markdown("""
        **How to use this tool:**
        1. Enter the exact job role you're applying for
        2. Copy and paste the complete job description
        3. Click "Generate Questions" to get tailored questions
        4. Click "Get Model Answer" for sample responses
        
        **Interview Preparation Tips:**
        - Practice your answers out loud
        - Prepare specific examples from your experience
        - Research the company culture and values
        - Prepare questions to ask the interviewer
        - Practice the STAR method for behavioral questions
        """)
        
        st.header("🔧 Settings")
        if st.button("🔄 Clear Session"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()

if __name__ == "__main__":
    main()
