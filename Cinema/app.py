from flask import Flask, render_template, request, redirect, url_for
from models import db
from services import TicketService, SessionService
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cinema.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
@app.route('/')
def index():
    tickets = TicketService.get_all_tickets()
    return render_template('ticket_list.html', tickets=tickets)
@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        session_id = request.form['session_id']
        price = request.form['price']
        is_sold = 'is_sold' in request.form
        TicketService.create_ticket(session_id, price, is_sold)
        return redirect(url_for('index'))
    sessions = SessionService.get_all_sessions()
    return render_template('ticket_form.html', sessions=sessions, ticket=None)

# UPDATE
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    ticket = TicketService.get_ticket(id)
    if request.method == 'POST':
        session_id = request.form['session_id']
        price = request.form['price']
        is_sold = 'is_sold' in request.form
        TicketService.update_ticket(id, session_id, price, is_sold)
        return redirect(url_for('index'))
    sessions = SessionService.get_all_sessions()
    return render_template('ticket_form.html', sessions=sessions, ticket=ticket)
@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    TicketService.delete_ticket(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)