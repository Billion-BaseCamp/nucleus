-- BLUE Express (Quarter.is_express). Run before deploying a service on the nucleus release that has this column:
-- the model selects it on every quarters read.
ALTER TABLE quarters ADD COLUMN IF NOT EXISTS is_express boolean NOT NULL DEFAULT false;
