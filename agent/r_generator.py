import os
import subprocess
from agent.planner import create_mapping_plan


def generate_r_script(plan):
    """
    Generate REAL SDTM mapping using sdtm.oak functions
    instead of plain dplyr mutate().
    """

    os.makedirs("output", exist_ok=True)

    temp_info = plan.get("TEMP", {})

    raw_column = temp_info.get("raw_column", "IT.TEMP")
    location_column = temp_info.get("location_column", "IT.TEMP_LOC")
    position_column = temp_info.get("position_column", "SUBPOS")

    r_code = f'''
library(sdtm.oak)
library(dplyr)

cat("Starting REAL SDTM.OAK VS mapping...\\n")

# --------------------------------------------------
# Read Raw Source Data
# --------------------------------------------------

raw_data <- read.csv("data/vs_raw.csv", stringsAsFactors = FALSE)
study_ct <- read.csv("data/sdtm_ct.csv", stringsAsFactors = FALSE)

cat("Raw data loaded successfully\\n")

# --------------------------------------------------
# Standardize raw column names for safety
# --------------------------------------------------

names(raw_data) <- gsub("\\\\.", "_", names(raw_data))

raw_temp_col <- "{raw_column}".replace(".", "_")
raw_loc_col  <- "{location_column}".replace(".", "_")
raw_pos_col  <- "{position_column}".replace(".", "_")

# --------------------------------------------------
# REAL SDTM.OAK PIPELINE
# --------------------------------------------------

vs <- raw_data %>%

  # Standard SDTM ID variables
  mutate(
    STUDYID = "STUDY001",
    DOMAIN  = "VS",
    USUBJID = paste("STUDY001", PATNUM, sep = "-")
  ) %>%

  # ---- Temperature Original Result ----
  assign_no_ct(
    tgt_var = "VSORRES",
    raw_var = raw_temp_col
  ) %>%

  # ---- Hardcoded Controlled Terms ----
  hardcode_ct(
    tgt_var = "VSTESTCD",
    value = "TEMP"
  ) %>%

  hardcode_ct(
    tgt_var = "VSTEST",
    value = "Temperature"
  ) %>%

  hardcode_ct(
    tgt_var = "VSORRESU",
    value = "F"
  ) %>%

  hardcode_ct(
    tgt_var = "VSSTRESU",
    value = "C"
  ) %>%

  # ---- Position Mapping ----
  assign_no_ct(
    tgt_var = "VSPOS",
    raw_var = raw_pos_col
  ) %>%

  # ---- Location Mapping ----
  assign_no_ct(
    tgt_var = "VSLOC",
    raw_var = raw_loc_col
  ) %>%

  # ---- Standard Result Conversion ----
  mutate(
    VSSTRESC = round((as.numeric(VSORRES) - 32) * 5/9, 2)
  ) %>%

  # Final SDTM selection
  select(
    STUDYID,
    DOMAIN,
    USUBJID,
    VSTESTCD,
    VSTEST,
    VSORRES,
    VSORRESU,
    VSSTRESC,
    VSSTRESU,
    VSPOS,
    VSLOC
  )

# --------------------------------------------------
# Export Final VS Domain
# --------------------------------------------------

write.csv(
  vs,
  "output/vs.csv",
  row.names = FALSE,
  na = ""
)

cat("REAL SDTM.OAK VS dataset created successfully\\n")
cat("Output file: output/vs.csv\\n")
'''

    with open("output/generated.R", "w", encoding="utf-8") as file:
        file.write(r_code)

    print("generated.R created successfully with REAL sdtm.oak mapping")


def run_r_script():
    """
    Execute generated R script
    """

    try:
        result = subprocess.run(
            ["Rscript", "output/generated.R"],
            capture_output=True,
            text=True
        )

        print("\n========== R OUTPUT ==========\n")
        print(result.stdout)

        if result.stderr:
            print("\n========== R ERRORS ==========\n")
            print(result.stderr)

        if result.returncode == 0:
            print("\nR script executed successfully")
        else:
            print("\nR script execution failed")

    except Exception as error:
        print("Failed to run R script:")
        print(error)


if __name__ == "__main__":
    print("Creating mapping plan from Planner...")

    plan = create_mapping_plan()

    if plan:
        print("Planner completed successfully")
        print("Generating REAL SDTM.OAK R script...")

        generate_r_script(plan)

        print("Running generated R script...")
        run_r_script()

    else:
        print("Planner failed. Cannot generate R script.")