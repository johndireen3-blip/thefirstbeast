import { Link } from 'react-router';
export function AboutStudy() {
  return <section className="page-section">
			<div className="page-content">
				<p className="eyebrow">ABOUT</p>
				<h1>About This Study</h1>
				<div className="page-prose">
					<p>The Lamb's Victory reads the Book of Revelation straight through, chapter by chapter, all twenty-two of them. That is what sets it apart from the rest of The Ephesus Challenge: not a study of one famous passage, but the whole book in order, so the beasts and the trumpets and the bowls are read where John put them &mdash; between the letters to the seven churches at the beginning and the city coming down out of heaven at the end.</p>
					<p>Its name comes from Revelation 17:14. The beasts make war on the Lamb, and the Lamb conquers them, &ldquo;for he is Lord of lords and King of kings.&rdquo;</p>
					<p><strong>How each chapter is built.</strong> Every chapter page gives the text, what it meant to the Christians who first received it, how the Church has read it since, and what the Fathers said &mdash; Irenaeus, Victorinus, Augustine, Bede and the others, quoted rather than summarized, so you can see where a reading comes from and judge it for yourself. Thirteen topic pages gather the questions that cross chapters: the two witnesses, the millennium, Armageddon, the 144,000, the four horsemen, the seven churches.</p>
					<p><strong>How it reads.</strong> It follows the Catholic way of reading Scripture: attentive to what the human author meant for his first readers, read within the whole of Scripture, and received within the living Tradition of the Church. The Catechism, the notes of the New American Bible and the Fathers guide the work, alongside the best scholarship of other Christian traditions.</p>
					<p>Three convictions shape every page:</p>
					<ul className="page-list">
						<li>Revelation is about Christ, not about calendars. Its symbols reveal the victory of the slain Lamb, not a timetable to decode.</li>
						<li>Discernment over fear. The book asks for wisdom and endurance, not panic.</li>
						<li>Charity in disagreement. Christians have read these chapters in many ways. Other views are presented fairly.</li>
					</ul>
					<h2>The emblem</h2>
					<p>The emblem shows the Lamb with the banner of his victory beneath seven stars. He is the Lamb who was slain and now stands (Revelation 5:6), who will conquer because he is Lord of lords and King of kings (17:14); the white banner with its red cross is the old Christian sign of his Resurrection. The seven stars are those he holds in his right hand, the angels of the seven churches (1:16, 20): the Lamb is shown with his Church.</p>
					<h2>Who makes it</h2>
					<p>Fr. John, a Catholic diocesan priest, chose the subject, sets the rules and directs the work; the pages are researched and written with Claude, an AI model made by Anthropic, and he reviews them. <Link className="page-link" to="/how-this-site-is-made">How this site is made</Link> sets out the rules and how sources are checked. The authority rests with Scripture, Tradition and the Magisterium.</p>
					<p>An independent project. Fr. John is a Catholic diocesan priest, but this project is his own and is not affiliated with or endorsed by his diocese, the USCCB, Anthropic, or any other organization. It does not replace the teaching of the Church, and Fr. John's own reflections are marked as his.</p>
					<h2>Your questions are welcome</h2>
					<p>This is the one site in the family that asks for them. If you have a question or a reflection, Fr. John would be glad to hear it on the <Link className="page-link" to="/discussion">Discussion page</Link>. Scholars and teachers who would like to contribute are welcome too; see <Link className="page-link" to="/contribute">Contribute</Link>.</p>
				</div>
			</div>
		</section>;
}
