/** Mirrors backend/app/schemas/health.py */
export interface Health {
  status: "ok";
  service: string;
  version: string;
  environment: string;
}
