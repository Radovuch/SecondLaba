from models import db, Ticket, Session

class TicketDAO:
    @staticmethod
    def get_all():
        return Ticket.query.all()

    @staticmethod
    def get_by_id(ticket_id):
        return Ticket.query.get(ticket_id)

    @staticmethod
    def create(session_id, price, is_sold):
        ticket = Ticket(session_id=session_id, price=price, is_sold=is_sold)
        db.session.add(ticket)
        db.session.commit()

    @staticmethod
    def update(ticket_id, session_id, price, is_sold):
        ticket = TicketDAO.get_by_id(ticket_id)
        if ticket:
            ticket.session_id = session_id
            ticket.price = price
            ticket.is_sold = is_sold
            db.session.commit()

    @staticmethod
    def delete(ticket_id):
        ticket = TicketDAO.get_by_id(ticket_id)
        if ticket:
            db.session.delete(ticket)
            db.session.commit()

class SessionDAO:
    @staticmethod
    def get_all():
        return Session.query.all()