/* FRAMEZERO - editable After Effects proof. Run from File > Scripts.
   Requires desktop AE. Uses native layers only. Not a verified AE render. */
(function(){
app.beginUndoGroup("FRAMEZERO Eclipse");
try {
 if(!app.project) app.newProject();
 var c=app.project.items.addComp("FRAMEZERO | ECLIPSE",1080,1920,1,3,60);
 c.bgColor=[0.015,0.02,0.04]; c.motionBlur=true;
 var bg=c.layers.addSolid([0.015,0.02,0.04],"Obsidian",1080,1920,1);
 var ring=c.layers.addShape();ring.name="Orbital line";
 var contents=ring.property("ADBE Root Vectors Group");
 var ellipse=contents.addProperty("ADBE Vector Shape - Ellipse");
 ellipse.property("ADBE Vector Ellipse Size").setValue([790,790]);
 var stroke=contents.addProperty("ADBE Vector Graphic - Stroke");
 stroke.property("ADBE Vector Stroke Color").setValue([1,.32,.07]);
 stroke.property("ADBE Vector Stroke Width").setValue(5);
 ring.property("ADBE Transform Group").property("ADBE Position").setValue([540,960]);
 ring.threeDLayer=true;ring.motionBlur=true;
 ring.property("ADBE Transform Group").property("ADBE Rotate Y").setValueAtTime(0,-35);
 ring.property("ADBE Transform Group").property("ADBE Rotate Y").setValueAtTime(3,30);
 var title=c.layers.addText("ECLIPSE");title.threeDLayer=true;title.motionBlur=true;
 var source=title.property("ADBE Text Properties").property("ADBE Text Document");
 var doc=source.value; doc.fontSize=180;doc.fillColor=[.81,.89,1];doc.justification=ParagraphJustification.CENTER_JUSTIFY;source.setValue(doc);
 var tr=title.property("ADBE Transform Group");
 tr.property("ADBE Position").setValue([540,980,-80]);
 var scale=tr.property("ADBE Scale");
 scale.setValueAtTime(0,[76,76,76]);scale.setValueAtTime(1.2,[100,100,100]);scale.setValueAtTime(3,[104,104,104]);
 var ease=new KeyframeEase(0,70);
 for(var k=1;k<=scale.numKeys;k++) scale.setTemporalEaseAtKey(k,[ease,ease,ease],[ease,ease,ease]);
 var camera=c.layers.addCamera("Eclipse camera",[540,960]);
 camera.property("ADBE Transform Group").property("ADBE Position").setValueAtTime(0,[650,960,-1550]);
 camera.property("ADBE Transform Group").property("ADBE Position").setValueAtTime(3,[500,960,-1380]);
 c.openInViewer();
} catch(e){alert("FRAMEZERO: "+e.toString());}
finally{app.endUndoGroup();}
})();
