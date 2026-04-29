
library(sdtm.oak)
library(dplyr)

# Read files
raw_data <- read.csv("data/vs_raw.csv")
study_ct <- read.csv("data/sdtm_ct.csv")

# TEMP mapping only (first version)

final_vs <- raw_data %>%
  mutate(
    STUDYID = "STUDY001",
    USUBJID = paste("STUDY001", PATNUM, sep = "-"),
    VSTESTCD = "TEMP",
    VSTEST = "Temperature",
    VSORRES = IT.TEMP,
    VSORRESU = "F",
    VSSTRESC = round((IT.TEMP - 32) * 5/9, 2),
    VSSTRESU = "C",
    VSPOS = SUBPOS,
    VSLOC = IT.TEMP_LOC
  ) %>%
  select(
    STUDYID,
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

write.csv(final_vs, "output/vs.csv", row.names = FALSE)

cat("VS dataset created successfully\n")
