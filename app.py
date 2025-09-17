from flask import Flask, render_template, request, jsonify, session, redirect
from flask_mail import Mail, Message
import requests
import os
import json

app = Flask(__name__)
app.secret_key = 'your-secret-key-for-sessions'
app.permanent_session_lifetime = 31536000  # 1 year in seconds

# Email configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME')  # Your Gmail address
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD')  # Your Gmail app password
app.config['MAIL_DEFAULT_SENDER'] = os.environ.get('MAIL_USERNAME')

mail = Mail(app)

# Translation dictionary
translations = {
    'fr': {
        # Navigation
        'nav_home': 'Accueil',
        'nav_services': 'Services',
        'nav_about': 'À Propos',
        'nav_contact': 'Contact',
        'nav_start': 'Commencer',
        
        # Home page
        'home_title': 'Excellence Financière.<br>Succès Stratégique.',
        'home_subtitle': 'Services comptables experts adaptés aux besoins de votre entreprise. Nous vous aidons à surmonter les défis financiers et à réaliser votre croissance au Québec.',
        'home_services_btn': 'Nos Services',
        'home_contact_btn': 'Contactez-nous',
        'home_why_title': 'Pourquoi FinancExpress',
        'home_why_subtitle': 'Nous associons une expertise approfondie à des solutions innovantes pour offrir des services financiers exceptionnels.',
        'home_analysis_title': 'Analyse Financière',
        'home_analysis_text': 'Analyse approfondie de vos données financières pour identifier les opportunités et atténuer les risques.',
        'home_optimization_title': 'Optimisation Fiscale',
        'home_optimization_text': 'Services de planification fiscale stratégique pour minimiser les obligations et maximiser les rendements.',
        'home_management_title': 'Gestion Financière',
        'home_management_text': 'Stratégies de gestion financière personnalisées pour vous aider à atteindre vos objectifs.',
        'home_cta_title': 'Prêt à renforcer votre position financière ?',
        'home_cta_text': 'Planifiez une consultation gratuite avec nos conseillers experts.',
        'home_cta_btn': 'Commencez Aujourd\'hui',
        
        # Services page
        'services_title': 'Nos Services',
        'services_subtitle': 'Solutions financières innovantes et personnalisées pour votre réussite',
        'service1_title': 'Tenue de Livres et Organisation Comptable',
        'service1_description': 'Notre activité clé de prestation de services de comptabilité et conseils est conçue pour garantir l\'excellence de votre gestion financière.',
        'service1_includes': 'Nos Services Comprennent',
        'service1_feature1': 'Collecte et analyse des données financières',
        'service1_feature2': 'Production d\'états financiers conformes',
        'service1_feature3': 'Vérification approfondie des données',
        'service1_feature4': 'Conseil personnalisé continu',
        'service2_title': 'Accompagnement au Financement',
        'service2_step1_title': 'Étape 1 : Diagnostic approfondi de la situation financière et des besoins',
        'service2_step1_feature1': 'Analyse détaillée des états financiers',
        'service2_step1_feature2': 'Évaluation des besoins en financement',
        'service2_step1_feature3': 'Identification des points forts et axes d\'amélioration',
        'service2_step1_feature4': 'Étude de la capacité de remboursement',
        'service2_step2_title': 'Étape 2 : Structuration du dossier selon les critères bancaires',
        'service2_step2_feature1': 'Constitution du business plan',
        'service2_step2_feature2': 'Préparation des documents comptables et financiers',
        'service2_step2_feature3': 'Élaboration des comptes prévisionnels',
        'service2_step2_feature4': 'Compilation des pièces justificatives requises',
        'service2_step3_title': 'Étape 3 : Préparation et présentation devant les établissements bancaires',
        'service2_step3_feature1': 'Sélection des établissements bancaires adaptés',
        'service2_step3_feature2': 'Préparation du pitch',
        'service2_step3_feature3': 'Organisation des rendez-vous',
        'service2_step3_feature4': 'Accompagnement lors des entretiens',
        'service2_step4_title': 'Étape 4 : Négociation des conditions de financement',
        'service2_step4_feature1': 'Analyse comparative des propositions',
        'service2_step4_feature2': 'Négociation des taux et conditions',
        'service2_step4_feature3': 'Optimisation des garanties',
        'service2_step4_feature4': 'Conseil sur le choix final',
        'service2_step5_title': 'Étape 5 : Suivi rigoureux auprès des institutions bancaires',
        'service2_step5_feature1': 'Coordination avec les services bancaires',
        'service2_step5_feature2': 'Suivi du processus de validation',
        'service2_step5_feature3': 'Assistance à la finalisation des contrats',
        'service2_step5_feature4': 'Support post-financement',
        'service3_title': 'Missions de Compilation et d\'Examen',
        'service3_description': 'Nos missions de compilation et d\'examen vous offrent une vision claire et précise de votre situation financière.',
        'service3_includes': 'Services Inclus',
        'service3_feature1': 'Organisation des données financières',
        'service3_feature2': 'Création d\'états financiers fiables',
        'service3_feature3': 'Identification des risques potentiels',
        'service3_feature4': 'Recommandations stratégiques',
        'services_cta_title': 'Prêt à optimiser votre performance financière ?',
        'services_cta_text': 'Contactez-nous pour une consultation personnalisée',
        'services_cta_btn': 'Commencer Maintenant',
        
        # About page
        'about_title': 'À Propos de Nous',
        'about_subtitle': 'Votre partenaire financier de confiance au Québec',
        'about_mission_title': 'Notre Mission',
        'about_mission_text1': 'FinancExpress opère dans l\'ensemble du Québec avec l\'ambition de devenir un acteur majeur dans le secteur financier. Notre mission est d\'accompagner nos clients dans leur croissance et d\'optimiser leur performance financière grâce à des solutions innovantes et personnalisées.',
        'about_mission_text2': 'Le cabinet offre une gamme complète de services, incluant des missions de compilation, d\'examen et d\'accompagnement au financement des entreprises, adaptés aux besoins spécifiques de chaque client.',
        'about_activities_title': 'Nos Activités Principales',
        'about_activities_subtitle': 'Des services complets pour répondre à vos besoins financiers',
        'about_accounting_title': 'Comptabilité et Conseils',
        'about_accounting_text': 'Services complets de tenue de livres et organisation comptable avec des outils avancés et une équipe d\'experts qualifiés.',
        'about_financing_title': 'Financement',
        'about_financing_text': 'Accompagnement personnalisé pour sécuriser les fonds nécessaires à votre croissance et développement.',
        'about_audit_title': 'Audit et Conformité',
        'about_audit_text': 'Services d\'examen et de compilation pour assurer la fiabilité et la conformité de vos données financières.',
        'about_cta_title': 'Prêt à collaborer avec nous ?',
        'about_cta_text': 'Découvrez comment nous pouvons vous aider à atteindre vos objectifs financiers.',
        'about_cta_btn': 'Contactez-nous',
        
        # Contact page
        'contact_title': 'Contactez-nous',
        'contact_subtitle': 'Prenez contact avec notre équipe pour vos questions, consultations ou assistance.',
        'contact_take_contact': 'Prenez Contact',
        'contact_office': 'Notre Bureau',
        'contact_phone': 'Téléphone',
        'contact_email': 'Courriel',
        'contact_hours': 'Heures d\'Ouverture',
        'contact_hours_text': 'Lundi-Vendredi: 9h00 - 18h00<br>Samedi-Dimanche: Fermé',
        'contact_send_message': 'Envoyez-nous un Message',
        'contact_name': 'Nom Complet*',
        'contact_email_field': 'Adresse Courriel*',
        'contact_phone_field': 'Numéro de Téléphone',
        'contact_subject': 'Sujet',
        'contact_message': 'Message*',
        'contact_send_btn': 'Envoyer le Message',
        'contact_location_title': 'Notre Emplacement',
        'contact_faq_title': 'Questions Fréquemment Posées',
        'contact_faq_subtitle': 'Trouvez les réponses aux questions courantes sur nos services et processus.',
        
        # Contact form options
        'contact_subject_general': 'Demande Générale',
        'contact_subject_tax': 'Services Fiscaux',
        'contact_subject_accounting': 'Services Comptables',
        'contact_subject_planning': 'Planification Financière',
        'contact_subject_advisory': 'Conseil aux Entreprises',
        'contact_subject_audit': 'Audit et Assurance',
        'contact_subject_wealth': 'Gestion de Patrimoine',
        
        # FAQ Questions and Answers
        'faq_q1': 'Comment programmer une consultation ?',
        'faq_a1': 'Vous pouvez programmer une consultation en remplissant notre formulaire de contact, en appelant notre bureau ou en nous envoyant un courriel. Nous vous répondrons dans les 24 heures ouvrables pour fixer un rendez-vous qui vous convient.',
        'faq_q2': 'Proposez-vous des consultations virtuelles ?',
        'faq_a2': 'Oui, nous proposons des consultations en personne et virtuelles par vidéoconférence pour s\'adapter à vos préférences et à votre emploi du temps.',
        'faq_q3': 'Quels documents dois-je préparer pour ma première rencontre ?',
        'faq_a3': 'Pour votre première rencontre, il est utile d\'apporter vos états financiers récents, déclarations fiscales, relevés de comptes d\'investissement et une liste de vos objectifs financiers. Nous vous fournirons une liste détaillée après la prise de rendez-vous.',
        'faq_q4': 'Combien coûtent vos services ?',
        'faq_a4': 'Nos tarifs varient en fonction des services spécifiques dont vous avez besoin et de la complexité de votre situation financière. Nous offrons une tarification transparente et discuterons de tous les frais lors de votre consultation initiale.',
        'faq_q5': 'Travaillez-vous avec des particuliers ou uniquement des entreprises ?',
        'faq_a5': 'Nous travaillons avec des particuliers et des entreprises de toutes tailles, offrant des services financiers adaptés aux besoins uniques de chaque client.',
        'faq_q6': 'À quelle fréquence examinerons-nous mon plan financier ?',
        'faq_a6': 'Nous programmons généralement des examens trimestriels pour la plupart des clients, mais la fréquence peut être ajustée selon vos préférences et besoins. Nous fournissons également un soutien continu et sommes disponibles pour répondre aux questions entre les réunions programmées.',
        
        # Footer
        'footer_description': 'Services comptables professionnels adaptés à vos besoins. Construisons ensemble votre succès financier au Québec.',
        'footer_services': 'Nos Services',
        'footer_navigation': 'Navigation',
        'footer_contact_us': 'Contactez-nous',
        'footer_privacy': 'Politique de Confidentialité',
        'footer_terms': 'Conditions d\'Utilisation',
        'footer_copyright': 'Tous droits réservés.'
    },
    'en': {
        # Navigation
        'nav_home': 'Home',
        'nav_services': 'Services',
        'nav_about': 'About',
        'nav_contact': 'Contact',
        'nav_start': 'Get Started',
        
        # Home page
        'home_title': 'Financial Excellence.<br>Strategic Success.',
        'home_subtitle': 'Expert accounting services tailored to your business needs. We help you overcome financial challenges and achieve growth in Quebec.',
        'home_services_btn': 'Our Services',
        'home_contact_btn': 'Contact Us',
        'home_why_title': 'Why FinancExpress',
        'home_why_subtitle': 'We combine deep expertise with innovative solutions to deliver exceptional financial services.',
        'home_analysis_title': 'Financial Analysis',
        'home_analysis_text': 'In-depth analysis of your financial data to identify opportunities and mitigate risks.',
        'home_optimization_title': 'Tax Optimization',
        'home_optimization_text': 'Strategic tax planning services to minimize obligations and maximize returns.',
        'home_management_title': 'Financial Management',
        'home_management_text': 'Personalized financial management strategies to help you achieve your goals.',
        'home_cta_title': 'Ready to strengthen your financial position?',
        'home_cta_text': 'Schedule a free consultation with our expert advisors.',
        'home_cta_btn': 'Start Today',
        
        # Services page
        'services_title': 'Our Services',
        'services_subtitle': 'Innovative and personalized financial solutions for your success',
        'service1_title': 'Bookkeeping and Accounting Organization',
        'service1_description': 'Our key activity of providing accounting services and advice is designed to ensure excellence in your financial management.',
        'service1_includes': 'Our Services Include',
        'service1_feature1': 'Collection and analysis of financial data',
        'service1_feature2': 'Production of compliant financial statements',
        'service1_feature3': 'Thorough data verification',
        'service1_feature4': 'Continuous personalized advice',
        'service2_title': 'Financing Support',
        'service2_step1_title': 'Step 1: Comprehensive diagnosis of financial situation and needs',
        'service2_step1_feature1': 'Detailed analysis of financial statements',
        'service2_step1_feature2': 'Assessment of financing needs',
        'service2_step1_feature3': 'Identification of strengths and areas for improvement',
        'service2_step1_feature4': 'Study of repayment capacity',
        'service2_step2_title': 'Step 2: File structuring according to banking criteria',
        'service2_step2_feature1': 'Business plan development',
        'service2_step2_feature2': 'Preparation of accounting and financial documents',
        'service2_step2_feature3': 'Development of projected accounts',
        'service2_step2_feature4': 'Compilation of required supporting documents',
        'service2_step3_title': 'Step 3: Preparation and presentation to banking institutions',
        'service2_step3_feature1': 'Selection of suitable banking institutions',
        'service2_step3_feature2': 'Pitch preparation',
        'service2_step3_feature3': 'Organization of appointments',
        'service2_step3_feature4': 'Support during interviews',
        'service2_step4_title': 'Step 4: Negotiation of financing conditions',
        'service2_step4_feature1': 'Comparative analysis of proposals',
        'service2_step4_feature2': 'Negotiation of rates and conditions',
        'service2_step4_feature3': 'Optimization of guarantees',
        'service2_step4_feature4': 'Advice on final choice',
        'service2_step5_title': 'Step 5: Rigorous follow-up with banking institutions',
        'service2_step5_feature1': 'Coordination with banking services',
        'service2_step5_feature2': 'Follow-up of the validation process',
        'service2_step5_feature3': 'Assistance in finalizing contracts',
        'service2_step5_feature4': 'Post-financing support',
        'service3_title': 'Compilation and Review Missions',
        'service3_description': 'Our compilation and review missions provide you with a clear and precise view of your financial situation.',
        'service3_includes': 'Services Included',
        'service3_feature1': 'Organization of financial data',
        'service3_feature2': 'Creation of reliable financial statements',
        'service3_feature3': 'Identification of potential risks',
        'service3_feature4': 'Strategic recommendations',
        'services_cta_title': 'Ready to optimize your financial performance?',
        'services_cta_text': 'Contact us for a personalized consultation',
        'services_cta_btn': 'Start Now',
        
        # About page
        'about_title': 'About Us',
        'about_subtitle': 'Your trusted financial partner in Quebec',
        'about_mission_title': 'Our Mission',
        'about_mission_text1': 'FinancExpress operates throughout Quebec with the ambition to become a major player in the financial sector. Our mission is to support our clients in their growth and optimize their financial performance through innovative and personalized solutions.',
        'about_mission_text2': 'The firm offers a complete range of services, including compilation missions, reviews, and business financing support, tailored to the specific needs of each client.',
        'about_activities_title': 'Our Main Activities',
        'about_activities_subtitle': 'Comprehensive services to meet your financial needs',
        'about_accounting_title': 'Accounting and Advisory',
        'about_accounting_text': 'Complete bookkeeping and accounting organization services with advanced tools and a team of qualified experts.',
        'about_financing_title': 'Financing',
        'about_financing_text': 'Personalized support to secure the funds necessary for your growth and development.',
        'about_audit_title': 'Audit and Compliance',
        'about_audit_text': 'Review and compilation services to ensure the reliability and compliance of your financial data.',
        'about_cta_title': 'Ready to work with us?',
        'about_cta_text': 'Discover how we can help you achieve your financial goals.',
        'about_cta_btn': 'Contact Us',
        
        # Contact page
        'contact_title': 'Contact Us',
        'contact_subtitle': 'Get in touch with our team for your questions, consultations, or assistance.',
        'contact_take_contact': 'Get In Touch',
        'contact_office': 'Our Office',
        'contact_phone': 'Phone',
        'contact_email': 'Email',
        'contact_hours': 'Business Hours',
        'contact_hours_text': 'Monday-Friday: 9:00 AM - 6:00 PM<br>Saturday-Sunday: Closed',
        'contact_send_message': 'Send Us a Message',
        'contact_name': 'Full Name*',
        'contact_email_field': 'Email Address*',
        'contact_phone_field': 'Phone Number',
        'contact_subject': 'Subject',
        'contact_message': 'Message*',
        'contact_send_btn': 'Send Message',
        'contact_location_title': 'Our Location',
        'contact_faq_title': 'Frequently Asked Questions',
        'contact_faq_subtitle': 'Find answers to common questions about our services and processes.',
        
        # Contact form options
        'contact_subject_general': 'General Inquiry',
        'contact_subject_tax': 'Tax Services',
        'contact_subject_accounting': 'Accounting Services',
        'contact_subject_planning': 'Financial Planning',
        'contact_subject_advisory': 'Business Advisory',
        'contact_subject_audit': 'Audit & Assurance',
        'contact_subject_wealth': 'Wealth Management',
        
        # FAQ Questions and Answers
        'faq_q1': 'How do I schedule a consultation?',
        'faq_a1': 'You can schedule a consultation by filling out our contact form, calling our office, or sending us an email. We will respond within 24 business hours to set up an appointment that works for you.',
        'faq_q2': 'Do you offer virtual consultations?',
        'faq_a2': 'Yes, we offer both in-person and virtual consultations via video conferencing to accommodate your preferences and schedule.',
        'faq_q3': 'What documents should I prepare for my first meeting?',
        'faq_a3': 'For your first meeting, it\'s helpful to bring your recent financial statements, tax returns, investment account statements, and a list of your financial goals. We will provide a detailed list after scheduling your appointment.',
        'faq_q4': 'How much do your services cost?',
        'faq_a4': 'Our fees vary depending on the specific services you need and the complexity of your financial situation. We offer transparent pricing and will discuss all fees during your initial consultation.',
        'faq_q5': 'Do you work with individuals or only businesses?',
        'faq_a5': 'We work with both individuals and businesses of all sizes, providing financial services tailored to the unique needs of each client.',
        'faq_q6': 'How often will we review my financial plan?',
        'faq_a6': 'We typically schedule quarterly reviews for most clients, but frequency can be adjusted based on your preferences and needs. We also provide ongoing support and are available to answer questions between scheduled meetings.',
        
        # Footer
        'footer_description': 'Professional accounting services tailored to your needs. Let\'s build your financial success together in Quebec.',
        'footer_services': 'Our Services',
        'footer_navigation': 'Navigation',
        'footer_contact_us': 'Contact Us',
        'footer_privacy': 'Privacy Policy',
        'footer_terms': 'Terms of Use',
        'footer_copyright': 'All rights reserved.'
    }
}

def get_language():
    return session.get('language', 'fr')

def get_translation(key):
    lang = get_language()
    return translations.get(lang, {}).get(key, key)

@app.context_processor
def inject_translation():
    return dict(t=get_translation, current_lang=get_language())

@app.route('/set_language/<language>')
def set_language(language):
    if language in ['fr', 'en']:
        session['language'] = language
        session.permanent = True
    # Force redirect to home page to ensure translation is applied
    from flask import redirect
    return redirect(request.referrer or '/')

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/ai-finance-tips')
def ai_finance_tips():
    return render_template('ai_finance_tips.html')

@app.route('/privacy')
def privacy():
    return render_template('privacy.html')

@app.route('/terms')
def terms():
    return render_template('terms.html')

@app.route('/api/contact', methods=['POST'])
def contact_form():
    try:
        data = request.json
        # Validate data (simplified for example)
        if not data.get('name') or not data.get('email') or not data.get('message'):
            return jsonify({'success': False, 'message': 'Required fields missing'}), 400
        
        # Create email message
        msg = Message(
            subject=f"New Contact Form Submission - {data.get('subject', 'General Inquiry')}",
            recipients=['mounsif.eljabri@financexpress.ca'],
            reply_to=data.get('email')
        )
        
        # Email body with form data
        msg.html = f"""
        <h2>New Contact Form Submission</h2>
        <p><strong>Name:</strong> {data.get('name')}</p>
        <p><strong>Email:</strong> {data.get('email')}</p>
        <p><strong>Phone:</strong> {data.get('phone', 'Not provided')}</p>
        <p><strong>Subject:</strong> {data.get('subject', 'General Inquiry')}</p>
        <p><strong>Message:</strong></p>
        <p>{data.get('message')}</p>
        <hr>
        <p><small>This message was sent from the FinancExpress website contact form.</small></p>
        """
        
        # Send the email
        mail.send(msg)
        
        return jsonify({
            'success': True, 
            'message': 'Contact form submitted successfully and email sent'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'An error occurred: {str(e)}'
        }), 500

@app.route('/api/finance-tips', methods=['POST'])
def get_finance_tips():
    try:
        data = request.json
        question = data.get('question')
        
        if not question:
            return jsonify({'success': False, 'message': 'Question is required'}), 400
            
        # Get API key from environment variable
        api_key = os.environ.get('PERPLEXITY_API_KEY')
        
        if not api_key:
            return jsonify({
                'success': False,
                'message': 'API key not configured. Please set the PERPLEXITY_API_KEY environment variable.'
            }), 500
            
        # Prepare the request to Perplexity API
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        
        # Create the prompt with a finance-specific system message
        payload = {
            "model": "llama-3.1-sonar-small-128k-online",
            "messages": [
                {
                    "role": "system",
                    "content": "You are a financial advisor AI assistant for FinAccounts, an accounting and finance company. Provide helpful, informative, and concise answers to financial questions. Include relevant facts, figures, and advice based on generally accepted financial principles. Make your answers specific to the user's question, and when appropriate, mention that complex financial decisions should be made with the help of a professional advisor. Cite reputable sources when providing specific advice or statistics."
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            "temperature": 0.2,
            "top_p": 0.9,
            "max_tokens": 1000,
            "search_recency_filter": "month",
            "frequency_penalty": 1,
            "return_related_questions": False
        }
        
        # Make the API request
        response = requests.post('https://api.perplexity.ai/chat/completions', 
                              headers=headers, 
                              json=payload)
        
        if response.status_code == 200:
            result = response.json()
            ai_response = result.get('choices', [{}])[0].get('message', {}).get('content', '')
            sources = result.get('citations', [])
            
            return jsonify({
                'success': True,
                'response': ai_response,
                'sources': sources
            })
        else:
            error_message = f"API Error: {response.status_code}"
            try:
                error_data = response.json()
                if 'error' in error_data:
                    error_message = f"API Error: {error_data['error']}"
            except:
                pass
                
            return jsonify({
                'success': False,
                'message': error_message
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'An error occurred: {str(e)}'
        }), 500

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)