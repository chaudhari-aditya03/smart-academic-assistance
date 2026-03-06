import os
import json
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
app.secret_key = 'smart-academic-assist-secret'

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')


def load_json(filename):
    with open(os.path.join(DATA_DIR, filename), 'r') as f:
        return json.load(f)


def analyze_topics(syllabus, papers):
    topic_counts = {}
    topic_subjects = {}
    for paper in papers:
        subject_name = paper.get('subject', '')
        for q in paper.get('questions', []):
            topic = q.get('topic', '')
            if topic:
                topic_counts[topic] = topic_counts.get(topic, 0) + 1
                topic_subjects[topic] = subject_name
    result = []
    for topic, freq in topic_counts.items():
        if freq >= 5:
            importance = 'High'
        elif freq >= 3:
            importance = 'Medium'
        else:
            importance = 'Low'
        result.append({
            'topic': topic,
            'frequency': freq,
            'importance': importance,
            'subject': topic_subjects[topic]
        })
    result.sort(key=lambda x: x['frequency'], reverse=True)
    return result


def generate_ai_response(message):
    msg = message.lower().strip()
    if any(word in msg for word in ['hello', 'hi', 'hey']):
        return "Hello! 👋 Welcome to Smart Academic Assist! I'm here to help you with your studies. You can ask me about data structures, algorithms, operating systems, networks, databases, or machine learning. What would you like to learn today?"
    elif any(word in msg for word in ['syllabus', 'unit']):
        return "📚 You can explore the complete syllabus on our Syllabus page! It's organized by subjects and units. Navigate to the Syllabus section from the top menu to find detailed topics, key concepts, and study tips for each unit."
    elif any(word in msg for word in ['book', 'reference', 'textbook']):
        return "📖 Check out our Books & References section! We have curated textbooks, reference books, and online resources for all subjects. Filter by subject to find the most relevant books. Classic recommendations: CLRS for DSA, Silberschatz for OS/DBMS!"
    elif any(word in msg for word in ['paper', 'question', 'exam', 'previous']):
        return "📝 Our Previous Year Papers section has past exam questions organized by subject and year (2019-2023). You can filter papers by subject and year. Practicing these questions is one of the best ways to prepare for exams!"
    elif any(word in msg for word in ['analysis', 'important', 'topic']):
        return "🔍 Visit our AI Analysis page to see which topics appear most frequently in past exams! Topics are classified as High, Medium, or Low importance based on their frequency in past papers. Focus on High importance topics first!"
    elif any(word in msg for word in ['data structure', 'algorithm', 'dsa']):
        return "🌳 Data Structures & Algorithms is foundational to CS! Key tips:\n• Master time/space complexity analysis\n• Practice Arrays, Linked Lists, Trees, and Graphs thoroughly\n• Learn sorting algorithms (Merge Sort, Quick Sort) by implementation\n• Dynamic Programming needs consistent practice - start simple\n• Use LeetCode/GeeksforGeeks for practice problems!"
    elif any(word in msg for word in ['os', 'operating system']):
        return "⚙️ Operating Systems covers process management, memory, and file systems. Key tips:\n• Draw process state diagrams to understand lifecycle\n• Practice CPU scheduling algorithms with Gantt charts\n• Memorize page replacement algorithms (LRU, FIFO, Optimal)\n• Understand Banker's algorithm for deadlock avoidance\n• Coffman conditions for deadlock are frequently asked in exams!"
    elif any(word in msg for word in ['network', 'networking', 'tcp']):
        return "🌐 Computer Networks is all about protocols and layers. Key tips:\n• Memorize all 7 OSI layers and their functions\n• Practice subnetting and CIDR calculations\n• Understand TCP three-way handshake and flow control\n• Study HTTP, DNS, SMTP application protocols\n• Network security (SSL/TLS) is increasingly important!"
    elif any(word in msg for word in ['database', 'dbms', 'sql', 'normalization']):
        return "🗄️ DBMS covers database design and SQL. Key tips:\n• Practice ER diagram creation for real-world scenarios\n• Master SQL JOINs, subqueries, and aggregate functions\n• Normalization (1NF to BCNF) is always asked in exams\n• Understand ACID properties and their importance\n• Practice B+ tree insertions and deletions!"
    elif any(word in msg for word in ['machine learning', 'ml', 'ai', 'artificial intelligence', 'neural']):
        return "🤖 Machine Learning is the future of computing! Key tips:\n• Understand bias-variance tradeoff deeply\n• Implement Linear Regression from scratch to understand gradient descent\n• Know when to use classification vs regression\n• PCA and clustering are important for unsupervised learning\n• Neural networks: understand backpropagation step by step\n• Focus on mathematics: linear algebra, statistics, calculus!"
    else:
        return "🎓 I'm your Smart Academic Assistant! I can help you with:\n• **DSA**: Algorithms, data structures tips\n• **OS**: Process management, scheduling, memory\n• **Networks**: Protocols, OSI model, TCP/IP\n• **DBMS**: SQL, normalization, transactions\n• **ML**: Algorithms, neural networks\n\nYou can also use the navigation menu to explore the Syllabus, Books, Previous Papers, and AI Analysis sections. What topic would you like help with?"


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/syllabus')
def syllabus():
    syllabus_data = load_json('syllabus.json')
    all_subjects = load_json('syllabus.json')
    subject_filter = request.args.get('subject', '')
    if subject_filter:
        syllabus_data = [s for s in syllabus_data if s['id'] == subject_filter]
    return render_template('syllabus.html', subjects=syllabus_data, subject_filter=subject_filter, all_subjects=all_subjects)


@app.route('/books')
def books():
    books_data = load_json('books.json')
    subject_filter = request.args.get('subject', '')
    if subject_filter:
        books_data = [b for b in books_data if b['subject_id'] == subject_filter]
    return render_template('books.html', books_data=books_data, subject_filter=subject_filter, all_subjects=load_json('syllabus.json'))


@app.route('/papers')
def papers():
    papers_data = load_json('papers.json')
    subject_filter = request.args.get('subject', '')
    year_filter = request.args.get('year', '')
    if subject_filter:
        papers_data = [p for p in papers_data if p['subject_id'] == subject_filter]
    if year_filter:
        papers_data = [p for p in papers_data if str(p['year']) == year_filter]
    return render_template('papers.html', papers=papers_data, subject_filter=subject_filter, year_filter=year_filter, all_subjects=load_json('syllabus.json'))


@app.route('/ai-assistant')
def ai_assistant():
    return render_template('ai_assistant.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    message = data.get('message', '')
    response = generate_ai_response(message)
    return jsonify({'response': response})


@app.route('/ai-analysis')
def ai_analysis():
    syllabus_data = load_json('syllabus.json')
    papers_data = load_json('papers.json')
    topics = analyze_topics(syllabus_data, papers_data)
    high_count = sum(1 for t in topics if t['importance'] == 'High')
    medium_count = sum(1 for t in topics if t['importance'] == 'Medium')
    low_count = sum(1 for t in topics if t['importance'] == 'Low')

    subjects_topics = {}
    for t in topics:
        subj = t['subject']
        if subj not in subjects_topics:
            subjects_topics[subj] = []
        subjects_topics[subj].append(t)

    return render_template('ai_analysis.html',
                           topics=topics,
                           subjects_topics=subjects_topics,
                           high_count=high_count,
                           medium_count=medium_count,
                           low_count=low_count,
                           total_count=len(topics))


if __name__ == '__main__':
    debug = os.environ.get('FLASK_DEBUG', 'false').lower() == 'true'
    app.run(debug=debug)
