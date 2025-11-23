"""
tasks.py - Task definitions for the Research and Writing System
"""

from crewai import Task
from typing import List

class ResearchWritingTasks:
    """Factory class for creating tasks"""
    
    def research_planning_task(self, agent, topic: str):
        """Task for planning the research approach"""
        return Task(
            description=f"""
            Create a comprehensive research plan for: {topic}
            
            Include:
            1. Key research questions
            2. Types of sources to consult
            3. Research methodology
            4. Potential challenges
            
            Output a structured research plan.
            """,
            agent=agent,
            expected_output="Detailed research plan with methodology"
        )
    
    def deep_research_task(self, agent, topic: str):
        """Task for conducting comprehensive research"""
        return Task(
            description=f"""
            Research '{topic}' thoroughly using multiple sources.
            
            Requirements:
            - Use at least 5 credible sources
            - Include recent information
            - Cover multiple perspectives
            - Check source credibility
            - Provide citations
            
            Compile findings into a research report.
            """,
            agent=agent,
            expected_output="Comprehensive research report with citations"
        )
    
    def fact_verification_task(self, agent, research: str):
        """Task for verifying facts and claims"""
        return Task(
            description=f"""
            Verify all facts in this research:
            {research[:500]}...
            
            Check:
            - Accuracy of statistics
            - Currency of information
            - Source reliability
            - Conflicting information
            
            Rate confidence level for each claim.
            """,
            agent=agent,
            expected_output="Fact-check report with confidence ratings"
        )
    
    def content_strategy_task(self, agent, topic: str, audience: str):
        """Task for developing content strategy"""
        return Task(
            description=f"""
            Create content strategy for '{topic}'
            Target audience: {audience}
            
            Include:
            - Content objectives
            - Key messages
            - Structure outline
            - Engagement tactics
            - Call-to-action
            
            Output a strategic blueprint.
            """,
            agent=agent,
            expected_output="Content strategy with structure outline"
        )
    
    def content_creation_task(self, agent, topic: str, research: str, strategy: str):
        """Task for creating the actual content"""
        return Task(
            description=f"""
            Write engaging content about '{topic}'
            
            Using research: {research[:300]}...
            Following strategy: {strategy[:300]}...
            
            Requirements:
            - 1000-1500 words
            - Engaging introduction
            - Clear structure
            - Evidence-based arguments
            - Strong conclusion
            
            Create publication-ready content.
            """,
            agent=agent,
            expected_output="High-quality written content"
        )
    
    def seo_optimization_task(self, agent, content: str, topic: str):
        """Task for SEO optimization"""
        return Task(
            description=f"""
            Optimize this content for search engines:
            {content[:500]}...
            
            Topic focus: {topic}
            
            Tasks:
            - Research keywords
            - Optimize headings
            - Create meta description
            - Ensure keyword density
            - Suggest links
            
            Provide SEO-optimized version.
            """,
            agent=agent,
            expected_output="SEO-optimized content with recommendations"
        )
    
    def editorial_review_task(self, agent, content: str):
        """Task for final editing"""
        return Task(
            description=f"""
            Perform final edit of:
            {content[:500]}...
            
            Check:
            - Grammar and spelling
            - Style consistency
            - Clarity and flow
            - Professional tone
            
            Deliver polished final version.
            """,
            agent=agent,
            expected_output="Professionally edited final content"
        )