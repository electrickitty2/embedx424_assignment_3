SRC_DIR   := raw_data
SRC_FILES := ${shell find ${SRC_DIR} -name '*.pgm'}
SRC_CTRL  := ${SRC_DIR}/labels.txt

DST_DIR   := dataset
DST_FILES := ${patsubst ${SRC_DIR}/%,${DST_DIR}/%,${SRC_FILES}}
CW_FILES  := ${foreach f,${SRC_FILES},${dir ${patsubst ${SRC_DIR}/%,${DST_DIR}/%,$f}}${notdir ${basename ${f}}}_cw.pgm}
CCW_FILES := ${foreach f,${SRC_FILES},${dir ${patsubst ${SRC_DIR}/%,${DST_DIR}/%,$f}}${notdir ${basename ${f}}}_ccw.pgm}
DST_CTRL  := ${DST_DIR}/labels.txt


.PHONY: all check-deps

dataset.zip		: ${DST_FILES}			\
			  ${CW_FILES}			\
			  ${CCW_FILES}			
	zip -m -r $@ ${DST_DIR} 


all:	check-deps			\
	${DST_FILES}			\
	${CW_FILES}			\
	${CCW_FILES}			\
	${DST_CTRL}
	@echo "Done. Processed ${words ${SRC_FILES}} files."


upload	:
	edge-impulse-uploader --api-key ${API_KEY} --format-openmv dataset

upload2	:
	for dir in raw_dataset/*.class; do \
		label=$$(basename $$dir .class); \
		edge-impulse-uploader --label $$label $$dir/*; \
	done

#
# Error checking for the commands and the input directories
#
check-deps:
	@command -v convert > /dev/null 2>&1 || \
		{ echo "Error: ImageMagick 'convert' not found. Install with: sudo apt install imagemagick"; exit 1; }
	@test -d "${SRC_DIR}" || { echo "Error: Source directory '${SRC_DIR}' not found."; exit 1; }
	@test -r "${SRC_DIR}" || { echo "Error: Source directory '${SRC_DIR}' is not readable."; exit 1; }

#
# Generate rules
#
define make_rules

${dir ${patsubst ${SRC_DIR}/%,${DST_DIR}/%,${1}}}${notdir ${basename ${1}}}_cw.pgm : ${1}
	@mkdir -p $${dir $$@}
	convert $$^ -background black -rotate 5 -quality 92 $$@

${dir ${patsubst ${SRC_DIR}/%,${DST_DIR}/%,${1}}}${notdir ${basename ${1}}}_ccw.pgm : ${1}
	@mkdir -p $${dir $$@}
	convert $$^ -background black -rotate -5 -quality 92 $$@

endef

${foreach f,${SRC_FILES},${eval ${call make_rules,$f}}}

define copy_rules

${patsubst ${SRC_DIR}/%,${DST_DIR}/%,${1}}: ${1}
	@mkdir -p $${dir $$@}
	cp $$^ $$@

endef

${foreach f,${SRC_FILES},${eval ${call copy_rules,$f}}}
${foreach f,${SRC_CTRL},${eval ${call copy_rules,$f}}}
