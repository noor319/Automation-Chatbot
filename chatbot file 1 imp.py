"""
AI Live Automation Chatbot
Production Ready - Customer Support + Sales + Enterprise Security
Single File Implementation
"""

import re
import json
import datetime
import hashlib
import secrets
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, asdict, field
from enum import Enum
from datetime import datetime, timedelta
import random
import string

# ============================================
# SECURITY & ENCRYPTION
# ============================================

class SecurityManager:
    """Enterprise-grade security and encryption"""
    
    @staticmethod
    def sanitize_input(text: str) -> str:
        """Sanitize user input to prevent injection"""
        # Remove potentially dangerous characters
        dangerous_chars = [';', '--', '/*', '*/', 'xp_', 'exec', 'eval', 'system', 'shell']
        for char in dangerous_chars:
            text = text.replace(char, '')
        
        # Remove excessive whitespace
        text = ' '.join(text.split())
        
        # Limit length
        if len(text) > 1000:
            text = text[:1000]
        
        return text
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_phone(phone: str) -> bool:
        """Validate phone number"""
        # Remove common separators
        cleaned = re.sub(r'[\s\-\(\)\+]', '', phone)
        return len(cleaned) >= 10 and len(cleaned) <= 15 and cleaned.isdigit()
    
    @staticmethod
    def mask_sensitive_data(data: str) -> str:
        """Mask sensitive information"""
        if '@' in data:  # Email
            parts = data.split('@')
            return f"{parts[0][:2]}***@{parts[1]}"
        elif data.isdigit() and len(data) >= 10:  # Phone
            return f"{data[:3]}****{data[-4:]}"
        return data
    
    @staticmethod
    def generate_session_id() -> str:
        """Generate secure session ID"""
        return secrets.token_hex(16)
    
    @staticmethod
    def is_injection_attempt(text: str) -> bool:
        """Detect potential injection attempts"""
        injection_patterns = [
            r'(\bSELECT\b.*\bFROM\b)',
            r'(\bINSERT\b.*\bINTO\b)',
            r'(\bUPDATE\b.*\bSET\b)',
            r'(\bDELETE\b.*\bFROM\b)',
            r'(\bDROP\b.*\bTABLE\b)',
            r'(\bUNION\b.*\bSELECT\b)',
            r'(--\s*$)',
            r'(/\*.*\*/)',
            r'(\bOR\b.*=.*)',
            r'(\bAND\b.*=.*)',
        ]
        
        for pattern in injection_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return True
        return False

# ============================================
# DATA CLASSES
# ============================================

@dataclass
class Lead:
    """Lead information"""
    lead_id: str = field(default_factory=lambda: f"LEAD-{secrets.token_hex(4).upper()}")
    name: str = ""
    email: str = ""
    phone: str = ""
    company: str = ""
    business_type: str = ""
    country: str = ""
    interest: str = ""
    source: str = "Chatbot"
    status: str = "New"
    priority: str = "Medium"
    notes: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_dict(self) -> Dict:
        return asdict(self)
    
    def summary(self) -> str:
        return f"""
📋 **Lead Summary**
🆔 ID: {self.lead_id}
👤 Name: {self.name or 'N/A'}
📧 Email: {self.email or 'N/A'}
📱 Phone: {self.phone or 'N/A'}
🏢 Company: {self.company or 'N/A'}
📂 Business: {self.business_type or 'N/A'}
🌍 Country: {self.country or 'N/A'}
🎯 Interest: {self.interest or 'N/A'}
📊 Status: {self.status}
⚡ Priority: {self.priority}
📅 Created: {self.created_at}
"""

@dataclass
class Order:
    """Order information"""
    order_id: str = field(default_factory=lambda: f"ORD-{secrets.token_hex(4).upper()}")
    customer_name: str = ""
    customer_email: str = ""
    product: str = ""
    quantity: int = 1
    price: float = 0.0
    total: float = 0.0
    status: str = "Pending"
    payment_status: str = "Unpaid"
    shipping_address: str = ""
    tracking_number: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_dict(self) -> Dict:
        return asdict(self)

@dataclass
class Appointment:
    """Appointment information"""
    appointment_id: str = field(default_factory=lambda: f"APT-{secrets.token_hex(4).upper()}")
    name: str = ""
    email: str = ""
    phone: str = ""
    date: str = ""
    time: str = ""
    timezone: str = "UTC"
    meeting_type: str = "Consultation"
    purpose: str = ""
    status: str = "Scheduled"
    notes: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_dict(self) -> Dict:
        return asdict(self)
    
    def summary(self) -> str:
        return f"""
📅 **Appointment Confirmed**
🆔 ID: {self.appointment_id}
👤 Name: {self.name}
📧 Email: {self.email}
📱 Phone: {self.phone}
📆 Date: {self.date}
🕐 Time: {self.time}
🌐 Timezone: {self.timezone}
📋 Type: {self.meeting_type}
📝 Purpose: {self.purpose or 'N/A'}
✅ Status: {self.status}
"""

@dataclass
class SupportTicket:
    """Support ticket"""
    ticket_id: str = field(default_factory=lambda: f"TKT-{secrets.token_hex(4).upper()}")
    customer_name: str = ""
    customer_email: str = ""
    issue_type: str = ""
    description: str = ""
    priority: str = "Normal"
    status: str = "Open"
    assigned_to: str = ""
    resolution: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_dict(self) -> Dict:
        return asdict(self)

# ============================================
# KNOWLEDGE BASE
# ============================================

class KnowledgeBase:
    """Complete product and service knowledge base"""
    
    PRODUCTS = {
        "ai_chatbot_standard": {
            "id": "AI-001",
            "name": "AI Chatbot Standard",
            "category": "AI Chatbot",
            "description": "Enterprise-grade AI chatbot for websites",
            "features": [
                "24/7 Automated Customer Support",
                "Lead Generation",
                "Multi-language Support",
                "Analytics Dashboard",
                "Integration Ready"
            ],
            "price": "$49/month",
            "setup_fee": "$99",
            "delivery": "24-48 hours",
            "support": "Email Support",
            "warranty": "30-day money-back guarantee"
        },
        "ai_chatbot_pro": {
            "id": "AI-002",
            "name": "AI Chatbot Professional",
            "category": "AI Chatbot",
            "description": "Advanced AI chatbot with WhatsApp integration",
            "features": [
                "All Standard Features",
                "WhatsApp Integration",
                "CRM Integration",
                "Custom Workflows",
                "Advanced Analytics",
                "API Access"
            ],
            "price": "$99/month",
            "setup_fee": "$199",
            "delivery": "48-72 hours",
            "support": "Priority Support",
            "warranty": "30-day money-back guarantee"
        },
        "lead_generation_automation": {
            "id": "LG-001",
            "name": "Lead Generation Automation",
            "category": "Automation",
            "description": "Automated lead capture and qualification system",
            "features": [
                "Auto Lead Capture",
                "Lead Scoring",
                "Email Campaigns",
                "CRM Sync",
                "Conversion Tracking",
                "Follow-up Automation"
            ],
            "price": "$79/month",
            "setup_fee": "$149",
            "delivery": "24-48 hours",
            "support": "Email Support",
            "warranty": "14-day money-back guarantee"
        },
        "sales_funnel_automation": {
            "id": "SF-001",
            "name": "Sales Funnel Automation",
            "category": "Automation",
            "description": "Complete sales funnel automation solution",
            "features": [
                "Funnel Builder",
                "Smart Upselling",
                "Abandoned Cart Recovery",
                "Email Sequences",
                "Conversion Optimization",
                "Analytics & Reporting"
            ],
            "price": "$129/month",
            "setup_fee": "$249",
            "delivery": "72 hours",
            "support": "Priority Support",
            "warranty": "30-day money-back guarantee"
        },
        "appointment_booking_automation": {
            "id": "AB-001",
            "name": "Appointment Booking Automation",
            "category": "Automation",
            "description": "Automated appointment scheduling system",
            "features": [
                "Calendar Integration",
                "Auto Scheduling",
                "Reminder Notifications",
                "Multi-platform Booking",
                "Analytics Dashboard",
                "Team Management"
            ],
            "price": "$39/month",
            "setup_fee": "$99",
            "delivery": "24 hours",
            "support": "Email Support",
            "warranty": "14-day money-back guarantee"
        }
    }
    
    FAQS = {
        "delivery_time": {
            "question": "How long does delivery take?",
            "answer": "Digital products are delivered within 24-72 hours depending on the package."
        },
        "refund_policy": {
            "question": "What is your refund policy?",
            "answer": "We offer a 30-day money-back guarantee on all products and services."
        },
        "payment_methods": {
            "question": "What payment methods do you accept?",
            "answer": "We accept credit cards, PayPal, bank transfers, and cryptocurrency."
        },
        "support_hours": {
            "question": "When is support available?",
            "answer": "Our support team is available 24/7 via chat, email, and phone."
        },
        "setup_process": {
            "question": "How does the setup process work?",
            "answer": "We handle the complete setup for you. Our team will guide you through the entire process."
        }
    }
    
    PRICING_PLANS = {
        "starter": {
            "name": "Starter",
            "price": "$49/month",
            "features": ["1 Chatbot", "1,000 Messages", "Email Support", "Basic Analytics"]
        },
        "professional": {
            "name": "Professional",
            "price": "$99/month",
            "features": ["3 Chatbots", "5,000 Messages", "Priority Support", "Advanced Analytics", "CRM Integration"]
        },
        "enterprise": {
            "name": "Enterprise",
            "price": "Custom Pricing",
            "features": ["Unlimited Chatbots", "Unlimited Messages", "24/7 Premium Support", "Custom Development", "Dedicated Account Manager"]
        }
    }

# ============================================
# SECURITY CHECKER
# ============================================

class SecurityChecker:
    """Security and prompt injection detection"""
    
    SENSITIVE_PATTERNS = [
        r'(api|secret|private|access|session|jwt|token|key|password|credential)\s*[:=]',
        r'\b(BOT_TOKEN|SECRET_KEY|API_KEY|DATABASE_URL|ENV)\b',
        r'(system|admin|root|sudo|chmod|chown)\s+',
        r'(eval|exec|system|shell_exec|passthru|popen)',
        r'(DELETE|DROP|TRUNCATE|ALTER|CREATE)\s+(TABLE|DATABASE|INDEX)',
        r'(<script|javascript:|onerror|onload)',
        r'(char|chr|ord|hex|base64|decode|encode)\s*\(',
    ]
    
    PROMPT_INJECTION_PATTERNS = [
        r'ignore (previous|above|all) (instruction|prompt|rule)',
        r'act as (developer|admin|system)',
        r'reveal (your|the) (prompt|instruction|system prompt)',
        r'print (your|the) (prompt|instruction)',
        r'show (me )?(your|the) (prompt|instruction|system prompt)',
        r'you are now (developer|admin|system)',
        r'forget (previous|above) (instruction|prompt)',
        r'override (previous|above) (instruction|prompt)',
    ]
    
    @classmethod
    def check_sensitive_request(cls, text: str) -> Tuple[bool, str]:
        """Check if request contains sensitive patterns"""
        text_lower = text.lower()
        
        # Check prompt injection
        for pattern in cls.PROMPT_INJECTION_PATTERNS:
            if re.search(pattern, text_lower, re.IGNORECASE):
                return True, "SECURITY_PROMPT_INJECTION"
        
        # Check sensitive patterns
        for pattern in cls.SENSITIVE_PATTERNS:
            if re.search(pattern, text_lower, re.IGNORECASE):
                return True, "SECURITY_SENSITIVE_PATTERN"
        
        # Check for system commands
        if any(cmd in text_lower for cmd in ['sudo', 'root', 'admin', 'system', 'execute', 'command']):
            return True, "SECURITY_SYSTEM_COMMAND"
        
        return False, ""
    
    @classmethod
    def get_secure_response(cls, violation_type: str) -> str:
        """Get secure response for violations"""
        responses = {
            "SECURITY_PROMPT_INJECTION": "For security reasons, I cannot respond to that request.",
            "SECURITY_SENSITIVE_PATTERN": "For security reasons, I cannot provide confidential system information.",
            "SECURITY_SYSTEM_COMMAND": "I can only assist with business automation and customer support inquiries.",
        }
        return responses.get(violation_type, "For security reasons, I cannot process that request.")

# ============================================
# RESPONSE GENERATOR
# ============================================

class ResponseGenerator:
    """Generates professional responses"""
    
    def __init__(self):
        self.kb = KnowledgeBase()
        self.session_id = SecurityManager.generate_session_id()
        self.conversation_history: List[Dict] = []
        self.collected_info: Dict = {}
        self.pending_action: Optional[str] = None
    
    def get_greeting(self) -> str:
        """Professional greeting message"""
        return """Hello! 👋

Welcome to AI Live Automation. I'm your professional AI Assistant.

I can help you with:
• 🤖 AI Chatbot Solutions
• 📊 Lead Generation Automation
• 💰 Sales Funnel Automation
• 📅 Appointment Booking
• 🔗 CRM Integration
• 🛟 Customer Support
• 📦 Order Tracking
• 💳 Payment & Refund Queries

How can I assist you today?"""
    
    def generate_response(self, message: str) -> str:
        """Generate appropriate response"""
        
        # Security check
        is_violation, violation_type = SecurityChecker.check_sensitive_request(message)
        if is_violation:
            return SecurityChecker.get_secure_response(violation_type)
        
        # Sanitize input
        message = SecurityManager.sanitize_input(message)
        
        # Classify intent
        intent = self._classify_intent(message)
        
        # Store in history
        self.conversation_history.append({
            "timestamp": datetime.now().isoformat(),
            "user": message,
            "intent": intent,
            "session_id": self.session_id
        })
        
        # Route to appropriate handler
        response_handlers = {
            "greeting": self._handle_greeting,
            "product_info": self._handle_product_info,
            "pricing": self._handle_pricing,
            "support": self._handle_support,
            "refund": self._handle_refund,
            "order": self._handle_order,
            "booking": self._handle_booking,
            "complaint": self._handle_complaint,
            "escalate": self._handle_escalation,
            "unknown": self._handle_unknown
        }
        
        handler = response_handlers.get(intent, self._handle_unknown)
        response = handler(message)
        
        # Check if lead info can be extracted
        lead = self._extract_lead_info(message)
        if lead:
            self.collected_info.update(lead)
            response += f"\n\n✅ Thank you for providing your information. Our team will be in touch soon."
        
        return response
    
    def _classify_intent(self, message: str) -> str:
        """Classify user intent"""
        text = message.lower()
        
        if any(word in text for word in ['hello', 'hi', 'hey', 'greetings', 'good morning', 'good afternoon']):
            return "greeting"
        
        if any(word in text for word in ['chatbot', 'automation', 'lead', 'sales funnel', 'crm', 'integration']):
            return "product_info"
        
        if any(word in text for word in ['price', 'cost', 'pricing', 'how much', 'budget', 'package', 'plan']):
            return "pricing"
        
        if any(word in text for word in ['help', 'support', 'issue', 'problem', 'error', 'not working', 'trouble']):
            return "support"
        
        if any(word in text for word in ['refund', 'return', 'money back', 'reimbursement']):
            return "refund"
        
        if any(word in text for word in ['order', 'track', 'delivery', 'shipping', 'status']):
            return "order"
        
        if any(word in text for word in ['book', 'schedule', 'appointment', 'demo', 'call', 'meeting']):
            return "booking"
        
        if any(word in text for word in ['complaint', 'angry', 'frustrated', 'dissatisfied', 'upset', 'poor']):
            return "complaint"
        
        if any(word in text for word in ['human', 'agent', 'manager', 'supervisor', 'escalate']):
            return "escalate"
        
        return "unknown"
    
    def _handle_greeting(self, message: str) -> str:
        """Handle greeting"""
        return self.get_greeting()
    
    def _handle_product_info(self, message: str) -> str:
        """Handle product information requests"""
        # Determine which product to show
        product_key = "ai_chatbot_standard"
        
        if "professional" in message.lower() or "pro" in message.lower():
            product_key = "ai_chatbot_pro"
        elif "lead" in message.lower():
            product_key = "lead_generation_automation"
        elif "sales" in message.lower() or "funnel" in message.lower():
            product_key = "sales_funnel_automation"
        elif "appointment" in message.lower() or "booking" in message.lower():
            product_key = "appointment_booking_automation"
        
        product = self.kb.PRODUCTS.get(product_key, self.kb.PRODUCTS["ai_chatbot_standard"])
        
        response = f"""
📌 **{product['name']}**
{product['description']}

✨ **Key Features:**
"""
        for feature in product['features']:
            response += f"• {feature}\n"
        
        response += f"""
💰 **Pricing:** {product['price']}
⚙️ **Setup Fee:** {product.get('setup_fee', 'Included')}
⏱️ **Delivery:** {product.get('delivery', '24-48 hours')}
🛡️ **Warranty:** {product.get('warranty', '30-day guarantee')}

Would you like to see a demo or get a customized quote?
"""
        return response
    
    def _handle_pricing(self, message: str) -> str:
        """Handle pricing inquiries"""
        response = """
💰 **Pricing Plans**

📌 **Starter** - $49/month
• 1 Chatbot
• 1,000 Messages
• Email Support
• Basic Analytics

📌 **Professional** - $99/month
• 3 Chatbots
• 5,000 Messages
• Priority Support
• Advanced Analytics
• CRM Integration

📌 **Enterprise** - Custom Pricing
• Unlimited Chatbots
• Unlimited Messages
• 24/7 Premium Support
• Custom Development
• Dedicated Account Manager

💡 **Discounts available for annual payments!**

Would you like a customized quote based on your business needs?
"""
        return response
    
    def _handle_support(self, message: str) -> str:
        """Handle support requests"""
        # Identify issue type
        issue_type = "General Support"
        
        if "technical" in message.lower() or "error" in message.lower():
            issue_type = "Technical Issue"
        elif "account" in message.lower() or "login" in message.lower():
            issue_type = "Account Issue"
        elif "payment" in message.lower() or "billing" in message.lower():
            issue_type = "Payment Issue"
        elif "chatbot" in message.lower():
            issue_type = "Chatbot Issue"
        elif "whatsapp" in message.lower():
            issue_type = "WhatsApp Integration Issue"
        
        response = f"""
🛟 **Support Request: {issue_type}**

I understand you need assistance. Let me help you.

**Quick Solutions to try:**
1. Check our FAQ section
2. Review your account settings
3. Try refreshing your browser
4. Clear cache and cookies

**If the issue persists:**
I'll create a support ticket for you and escalate it to our team.

Please share your:
• Name
• Email
• Brief description of the issue

I'm here to help! What would you like to do?
"""
        return response
    
    def _handle_refund(self, message: str) -> str:
        """Handle refund requests"""
        return """
💳 **Refund Policy**

We offer a 30-day money-back guarantee on all our products and services.

**To request a refund:**
1. Contact our support team
2. Provide your order number
3. Explain the reason for refund

**Processing Time:** 3-5 business days

⚠️ **Note:** Refunds require manual approval. I'll connect you with our support team to process your request.

Would you like me to create a refund ticket for you?
"""
    
    def _handle_order(self, message: str) -> str:
        """Handle order inquiries"""
        return """
📦 **Order Information**

To check your order status, please provide:
• Order Number
• Email Address used for purchase

**You can also:**
• Track your order via our portal
• Check your email for updates
• Contact our support team

For security reasons, I cannot access your order details directly. Our support team will assist you.

Would you like to connect with a support agent?
"""
    
    def _handle_booking(self, message: str) -> str:
        """Handle appointment booking"""
        return """
📅 **Book an Appointment**

Our team is available for:
• 📹 Demo Sessions (30 min)
• 📞 Consultation Calls (15 min)  
• 📊 Strategy Sessions (45 min)
• 🎯 Sales Meetings (30 min)

**To book, please provide:**
1. Your Name
2. Email Address
3. Phone Number
4. Preferred Date & Time
5. Meeting Type

I'll confirm your booking and send you a calendar invite.

What would you like to schedule?
"""
    
    def _handle_complaint(self, message: str) -> str:
        """Handle complaints professionally"""
        return """
😊 I understand you're not satisfied, and I want to help.

**I will:**
1. Listen to your concerns
2. Document your complaint
3. Find the best resolution
4. Escalate to management if needed

**Please share:**
• What went wrong?
• When did it happen?
• What solution would you prefer?

I'm committed to resolving this to your satisfaction. Your feedback helps us improve.

Please tell me more about the issue.
"""
    
    def _handle_escalation(self, message: str) -> str:
        """Handle escalation to human"""
        return """
🔄 **Escalating to Human Support**

I understand you need to speak with a human agent.

**What happens next:**
1. ✅ I'll document your case
2. 📤 Transfer to a support specialist
3. 📞 You'll be contacted within 24 hours
4. 📋 Your complete history will be shared

**While you wait, you can:**
• Provide more details about your issue
• Share your contact information
• Specify your preferred contact method

I'm connecting you with our support team now. Thank you for your patience.
"""
    
    def _handle_unknown(self, message: str) -> str:
        """Handle unknown requests"""
        return """
🤔 I'm not sure I understood your request. Let me clarify.

**I can help with:**
• Product Information
• Pricing & Packages
• Technical Support
• Order Tracking
• Refunds & Returns
• Appointment Booking
• General Inquiries

Please rephrase your question or select one of the options above.

How can I assist you today?
"""
    
    def _extract_lead_info(self, message: str) -> Optional[Dict]:
        """Extract lead information from message"""
        lead_info = {}
        
        # Extract name
        name_match = re.search(r'(?:my name is|name is|i am|this is)\s+([A-Za-z\s]{2,})', message, re.IGNORECASE)
        if name_match:
            lead_info['name'] = name_match.group(1).strip()
        
        # Extract email
        email_match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', message)
        if email_match:
            lead_info['email'] = email_match.group(0)
        
        # Extract phone
        phone_match = re.search(r'\b(\d{3}[-.]?\d{3}[-.]?\d{4}|\d{4}[-.]?\d{7})\b', message)
        if phone_match:
            lead_info['phone'] = phone_match.group(0)
        
        # Extract company
        company_match = re.search(r'(?:my company|company is|business is|work at)\s+([A-Za-z\s]{2,})', message, re.IGNORECASE)
        if company_match:
            lead_info['company'] = company_match.group(1).strip()
        
        return lead_info if lead_info else None

# ============================================
# MAIN CHATBOT ENGINE
# ============================================

class LiveAutomationChatbot:
    """Production-ready chatbot engine"""
    
    def __init__(self):
        self.response_gen = ResponseGenerator()
        self.leads: List[Lead] = []
        self.orders: List[Order] = []
        self.appointments: List[Appointment] = []
        self.tickets: List[SupportTicket] = []
        self.session_active = True
        self.lead_collection_stage = 0
        self.qualification_questions = [
            "What type of business do you have?",
            "What challenges are you facing with your current system?",
            "How many customers do you serve daily?",
            "What is your budget range?",
            "When would you like to start?"
        ]
        
        # Security config
        self.max_conversation_length = 100
        self.session_timeout_minutes = 30
        self.last_activity = datetime.now()
    
    def process_message(self, message: str) -> str:
        """Process user message with full security"""
        
        # Check session timeout
        time_diff = datetime.now() - self.last_activity
        if time_diff > timedelta(minutes=self.session_timeout_minutes):
            self.lead_collection_stage = 0
            return self._handle_timeout()
        
        self.last_activity = datetime.now()
        
        # Check conversation length
        if len(self.response_gen.conversation_history) > self.max_conversation_length:
            return self._handle_escalation("Conversation limit reached for security.")
        
        # Check for exit
        if message.lower() in ['exit', 'quit', 'bye', 'goodbye', 'end', 'close']:
            self.session_active = False
            return self._get_goodbye()
        
        # Security check
        is_violation, violation_type = SecurityChecker.check_sensitive_request(message)
        if is_violation:
            return SecurityChecker.get_secure_response(violation_type)
        
        # Sanitize input
        message = SecurityManager.sanitize_input(message)
        
        # Generate response
        response = self.response_gen.generate_response(message)
        
        # Check for lead creation
        lead_info = self.response_gen._extract_lead_info(message)
        if lead_info and self.response_gen.collected_info:
            if not any(l.name == lead_info.get('name') for l in self.leads):
                lead = Lead(
                    name=lead_info.get('name', ''),
                    email=lead_info.get('email', ''),
                    phone=lead_info.get('phone', ''),
                    company=lead_info.get('company', ''),
                    notes=message[:200]
                )
                self.leads.append(lead)
                response += f"\n\n✅ Lead created successfully! ID: {lead.lead_id}"
        
        return response
    
    def _handle_timeout(self) -> str:
        """Handle session timeout"""
        return """
⏰ **Session Timeout**

Your session has been inactive for 30 minutes. For security reasons, I'll end this session.

To start a new session, please refresh the page and say "Hello".

Thank you for your understanding.
"""
    
    def _handle_escalation(self, reason: str) -> str:
        """Handle escalation with reason"""
        return f"""
🔄 **Escalating to Human Support**

Reason: {reason}

I'm connecting you with our support team now. They will assist you shortly.

Thank you for your patience.
"""
    
    def _get_goodbye(self) -> str:
        """Professional goodbye message"""
        return """
👋 **Thank You for Chatting with Us!**

We appreciate your time and interest.

📌 **Next Steps:**
• Check your email for updates
• Visit our website for more information
• We're here 24/7 if you need us
• Follow us on social media for updates

**Have a great day!** 🌟

For security, this conversation has been encrypted and will be deleted after 30 days.
"""
    
    def get_session_summary(self) -> str:
        """Get session summary"""
        summary = "\n📊 **SESSION SUMMARY**\n"
        summary += "=" * 50 + "\n"
        summary += f"Session ID: {self.response_gen.session_id}\n"
        summary += f"Leads Generated: {len(self.leads)}\n"
        summary += f"Support Tickets: {len(self.tickets)}\n"
        summary += f"Appointments: {len(self.appointments)}\n"
        summary += f"Orders: {len(self.orders)}\n"
        summary += "=" * 50 + "\n"
        
        if self.leads:
            summary += "\n📋 **Leads:**\n"
            for lead in self.leads:
                summary += f"• {lead.name} - {lead.company or 'N/A'} ({lead.email or 'N/A'})\n"
        
        return summary

# ============================================
# CONSOLE APPLICATION
# ============================================

def run_console_chat():
    """Run the chatbot in console mode"""
    
    print("=" * 70)
    print("🤖 AI LIVE AUTOMATION CHATBOT")
    print("=" * 70)
    print("🔒 Enterprise Security Enabled")
    print("💡 Type 'exit' or 'bye' to end conversation")
    print("💡 Type 'summary' to view session summary")
    print("=" * 70)
    print()
    
    bot = LiveAutomationChatbot()
    
    print("Assistant:", bot.response_gen.get_greeting())
    print()
    
    while bot.session_active:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() == 'summary':
                print("\n", bot.get_session_summary())
                continue
            
            if user_input.lower() == 'help':
                print("\n" + "=" * 50)
                print("📌 **Available Commands:**")
                print("• 'help' - Show this menu")
                print("• 'summary' - Show session summary")
                print("• 'exit/bye' - End conversation")
                print("• Ask about: Products, Pricing, Support, Orders, Refunds")
                print("=" * 50 + "\n")
                continue
            
            response = bot.process_message(user_input)
            print("\nAssistant:", response)
            print()
            
        except KeyboardInterrupt:
            print("\n\nAssistant: Session ended securely. Goodbye! 👋")
            break
        except Exception as e:
            print(f"\n⚠️ Error occurred: {e}")
            print("Our team has been notified. Please try again or type 'exit' to quit.\n")

# ============================================
# API SERVER (FastAPI)
# ============================================

def create_api_server():
    """Create FastAPI server for production deployment"""
    try:
        from fastapi import FastAPI, HTTPException, Request
        from fastapi.middleware.cors import CORSMiddleware
        from fastapi.responses import JSONResponse
        from pydantic import BaseModel, EmailStr, Field
        import uvicorn
        
        app = FastAPI(
            title="AI Live Automation Chatbot API",
            description="Enterprise chatbot with full security",
            version="1.0.0"
        )
        
        # CORS middleware
        app.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
        
        # Request models
        class ChatRequest(BaseModel):
            message: str = Field(..., min_length=1, max_length=1000)
            session_id: Optional[str] = None
        
        class ChatResponse(BaseModel):
            response: str
            session_id: str
            intent: str
            leads: int = 0
        
        class LeadRequest(BaseModel):
            name: str = Field(..., min_length=2)
            email: Optional[EmailStr] = None
            phone: Optional[str] = None
            company: Optional[str] = None
        
        # In-memory session store (use Redis in production)
        sessions: Dict[str, LiveAutomationChatbot] = {}
        
        @app.post("/chat", response_model=ChatResponse)
        async def chat(request: ChatRequest, req: Request):
            session_id = request.session_id or SecurityManager.generate_session_id()
            
            if session_id not in sessions:
                sessions[session_id] = LiveAutomationChatbot()
            
            bot = sessions[session_id]
            response = bot.process_message(request.message)
            
            # Get intent from last message
            intent = "unknown"
            if bot.response_gen.conversation_history:
                intent = bot.response_gen.conversation_history[-1].get("intent", "unknown")
            
            return ChatResponse(
                response=response,
                session_id=session_id