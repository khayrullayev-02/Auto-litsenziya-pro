from database import engine
from sqlalchemy import text

def init_triggers():
    with engine.connect() as conn:
        conn.execute(text("""
        CREATE OR REPLACE FUNCTION check_driver_limit()
        RETURNS TRIGGER AS $$
        BEGIN
          IF (SELECT COUNT(*) FROM vehicle_drivers WHERE vehicle_id = NEW.vehicle_id) >= 2 THEN
            RAISE EXCEPTION 'Maximum 2 drivers allowed per vehicle';
          END IF;
          RETURN NEW;
        END;
        $$ LANGUAGE plpgsql;

        CREATE TRIGGER driver_limit_trigger
        BEFORE INSERT ON vehicle_drivers
        FOR EACH ROW EXECUTE FUNCTION check_driver_limit();
        """))
        conn.commit()

if __name__ == "__main__":
    init_triggers()